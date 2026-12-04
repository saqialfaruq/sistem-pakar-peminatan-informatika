"""
Antarmuka CLI (Command-Line Interface) Sistem Pakar
Rekomendasi Jalur Belajar dan Peminatan Mahasiswa Informatika.
"""

import json
import sys
from pathlib import Path
from engine.inference_engine import InferenceEngine

CF_SCALE = {
    "0": (0.0, "Tidak Minat / Tidak Sesuai"),
    "1": (0.2, "Kurang Yakin"),
    "2": (0.4, "Sedikit Yakin"),
    "3": (0.6, "Cukup Yakin"),
    "4": (0.8, "Yakin"),
    "5": (1.0, "Sangat Yakin")
}


def print_header() -> None:
    print("=" * 72)
    print("  SISTEM PAKAR REKOMENDASI JALUR BELAJAR & PEMINATAN INFORMATIKA")
    print("  Metode: Forward Chaining + Certainty Factor (CF)")
    print("=" * 72)


def display_explanation_report(result: dict) -> None:
    """Menampilkan hasil kesimpulan beserta penjelasan (Explanation Facility)."""
    print("" + "-" * 72)
    print("HASIL DIAGNOSIS & REKOMENDASI PEMINATAN")
    print("-" * 72)

    if result["status"] != "success":
        print(f"[INFO] {result['message']}")
        if result["fulfilled_facts"]:
            print("Fakta yang Anda masukkan:")
            for fid, info in result["fulfilled_facts"].items():
                print(f"  - [{fid}] {info['description']} (CF User = {info['user_cf']})")
        print("-" * 72)
        return

    # 1. Kesimpulan Utama & Peringkat Peminatan
    for idx, rec in enumerate(result["recommendations"], start=1):
        badge = " [REKOMENDASI UTAMA]" if idx == 1 else ""
        print(f"{idx}. {rec['name']}{badge}")
        print(f"   Tingkat Kepastian (CF) : {rec['cf_final']:.4f} ({rec['percentage']:.2f}%)")
        print(f"   Deskripsi              : {rec['description']}")
        print(f"   Mata Kuliah Terkait    : {', '.join(rec['recommended_courses'])}")
        print(f"   Prospek Karier         : {', '.join(rec['career_paths'])}")

    # 2. Fasilitas Penjelasan (Explanation Facility)
    print("" + "=" * 72)
    print("FASILITAS PENJELASAN (EXPLANATION FACILITY)")
    print("=" * 72)

    print("A. Jejak Fakta Terpenuhi (Working Memory):")
    for fid, info in result["fulfilled_facts"].items():
        print(f"   - {fid}: {info['description']} -> CF User = {info['user_cf']}")

    print("B. Aturan yang Aktif (Fired Rules):")
    for rule in result["fired_rules"]:
        cond_str = " AND ".join(rule["conditions"])
        print(f"   - [{rule['rule_id']}] IF ({cond_str}) THEN {rule['conclusion']}")
        print(f"     Keterangan : {rule['description']}")
        print(
            f"     Perhitungan: min({rule['min_user_cf']}) * CF_pakar({rule['expert_cf']}) "
            f"= {rule['rule_cf']:.4f}"
        )

    print("C. Rincian Kombinasi Certainty Factor per Peminatan:")
    for rec in result["recommendations"]:
        print(f"   * {rec['specialization_id']} ({rec['name']}):")
        for step in rec["calculation_steps"]:
            if step["step"] == 1:
                print(
                    f"     Langkah {step['step']} ({step['rule_id']}): "
                    f"CF_awal = {step['cf_after']:.4f}"
                )
            else:
                print(
                    f"     Langkah {step['step']} ({step['rule_id']}): "
                    f"{step['cf_prev']:.4f} + {step['cf_rule']:.4f} * (1 - {step['cf_prev']:.4f}) "
                    f"= {step['cf_after']:.4f}"
                )
    print("=" * 72)


def run_interactive_consultation(engine: InferenceEngine) -> None:
    """Menjalankan sesi tanya-jawab interaktif melalui terminal."""
    print("Jawab setiap pernyataan berikut sesuai tingkat keyakinan/minat Anda:")
    for key, (val, label) in CF_SCALE.items():
        print(f"  [{key}] {label} (CF = {val})")
    print("-" * 72)

    user_facts = {}
    for fact_id, description in engine.facts.items():
        while True:
            raw = input(f"[{fact_id}] {description}? (0-5): ").strip()
            if raw in CF_SCALE:
                cf_val = CF_SCALE[raw][0]
                if cf_val > 0.0:
                    user_facts[fact_id] = cf_val
                break
            print("  [!] Input tidak valid. Masukkan angka 0 sampai 5.")

    result = engine.infer(user_facts)
    display_explanation_report(result)


def run_test_suite(engine: InferenceEngine, test_file: str) -> None:
    """Menjalankan 10 skenario pengujian otomatis dari tests/test_cases.json."""
    test_path = Path(test_file)
    if not test_path.exists():
        print(f"[ERROR] File pengujian tidak ditemukan: {test_path}")
        return

    with open(test_path, "r", encoding="utf-8") as f:
        test_cases = json.load(f)

    print("" + "=" * 72)
    print(f"MENJALANKAN {len(test_cases)} SKENARIO PENGUJIAN OTOMATIS")
    print("=" * 72)

    passed_count = 0
    for tc in test_cases:
        result = engine.infer(tc["input_facts"])
        actual_top = (
            result["recommendations"][0]["specialization_id"]
            if result["recommendations"]
            else result["status"]
        )
        actual_cf = (
            result["recommendations"][0]["cf_final"]
            if result["recommendations"]
            else 0.0
        )

        is_match = actual_top == tc["expected_top_id"]
        if is_match:
            passed_count += 1
        status_str = "SESUAI (PASS)" if is_match else "TIDAK SESUAI (FAIL)"

        print(f"[{tc['id']}] {tc['scenario_name']}")
        print(f"      Input Fakta     : {tc['input_facts']}")
        print(f"      Ekspektasi      : {tc['expected_label']}")
        print(f"      Output Sistem   : {actual_top} (CF = {actual_cf:.4f}) | Status: {status_str}")

    print("-" * 72)
    print(f"Ringkasan Pengujian: {passed_count}/{len(test_cases)} skenario SESUAI.")
    print("=" * 72)


def main() -> None:
    kb_file = Path(__file__).parent / "knowledge_base" / "rules.json"
    test_file = Path(__file__).parent / "tests" / "test_cases.json"

    try:
        engine = InferenceEngine(str(kb_file))
    except Exception as exc:
        print(f"[FATAL ERROR] Gagal memuat sistem pakar: {exc}")
        sys.exit(1)

    while True:
        print_header()
        print("Menu Utama:")
        print("  1. Mulai Konsultasi Peminatan (Interaktif)")
        print("  2. Lihat Daftar Basis Pengetahuan (Fakta & Aturan)")
        print("  3. Jalankan 10 Skenario Pengujian (Test Cases)")
        print("  4. Keluar")
        choice = input("Pilih menu (1-4): ").strip()

        if choice == "1":
            run_interactive_consultation(engine)
        elif choice == "2":
            print("--- DAFTAR FAKTA (GEJALA/MINAT) ---")
            for fid, desc in engine.facts.items():
                print(f"  {fid}: {desc}")
            print("--- DAFTAR ATURAN (RULES) ---")
            for r in engine.rules:
                print(
                    f"  {r['id']}: IF {' AND '.join(r['conditions'])} "
                    f"THEN {r['conclusion']} (CF Pakar = {r['cf_expert']})"
                )
        elif choice == "3":
            run_test_suite(engine, str(test_file))
        elif choice == "4":
            print("Terima kasih telah menggunakan Sistem Pakar Peminatan Informatika.")
            break
        else:
            print("[!] Pilihan menu tidak valid. Silakan pilih angka 1 hingga 4.")

        input("Tekan ENTER untuk kembali ke menu utama...")


if __name__ == "__main__":
    main()
