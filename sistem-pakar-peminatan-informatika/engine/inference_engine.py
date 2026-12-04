"""
Mesin Inferensi Sistem Pakar Rekomendasi Peminatan Informatika.
Mengimplementasikan algoritma Forward Chaining yang dipadukan dengan Certainty Factor (CF).
"""

import json
from pathlib import Path
from typing import Dict, List, Any


class InferenceEngine:
    """Mesin inferensi berbasis aturan (Rule-Based) dengan Forward Chaining & Certainty Factor."""

    def __init__(self, kb_path: str):
        self.kb_path = Path(kb_path)
        self.knowledge_base = self._load_knowledge_base()
        self.facts: Dict[str, str] = self.knowledge_base.get("facts", {})
        self.specializations: Dict[str, Any] = self.knowledge_base.get("specializations", {})
        self.rules: List[Dict[str, Any]] = self.knowledge_base.get("rules", [])

    def _load_knowledge_base(self) -> Dict[str, Any]:
        """Memuat basis pengetahuan dari file JSON dan memvalidasi keberadaannya."""
        if not self.kb_path.exists():
            raise FileNotFoundError(f"File basis pengetahuan tidak ditemukan: {self.kb_path}")
        with open(self.kb_path, "r", encoding="utf-8") as file:
            return json.load(file)

    @staticmethod
    def calculate_rule_cf(user_cfs: List[float], expert_cf: float) -> float:
        """
        Menghitung CF untuk satu aturan menggunakan operator konjungsi AND:
        CF(H, E) = min(CF_user_1, CF_user_2, ..., CF_user_n) * CF_expert
        """
        min_user_cf = min(user_cfs)
        return round(min_user_cf * expert_cf, 4)

    @staticmethod
    def combine_cf(cf_old: float, cf_new: float) -> float:
        """
        Menggabungkan dua nilai CF positif untuk hipotesis kesimpulan yang sama:
        CF_combine = CF_old + CF_new * (1 - CF_old)
        """
        combined = cf_old + cf_new * (1.0 - cf_old)
        return round(combined, 4)

    def infer(self, user_facts: Dict[str, float]) -> Dict[str, Any]:
        """
        Menjalankan proses Forward Chaining dan perhitungan Certainty Factor.

        Args:
            user_facts: Dictionary berisi {kode_fakta: nilai_cf_user (0.0 - 1.0)}

        Returns:
            Dictionary hasil inferensi lengkap dengan jejak aturan aktif (explanation facility).
        """
        # Filter hanya fakta valid yang memiliki nilai keyakinan > 0
        valid_facts = {
            code: cf
            for code, cf in user_facts.items()
            if code in self.facts and isinstance(cf, (int, float)) and 0.0 < cf <= 1.0
        }

        if not valid_facts:
            return {
                "status": "no_facts",
                "message": "Tidak ada fakta valid dengan nilai keyakinan > 0 yang diberikan.",
                "recommendations": [],
                "fired_rules": [],
                "fulfilled_facts": {}
            }

        fired_rules = []
        hypothesis_scores: Dict[str, float] = {}
        hypothesis_traces: Dict[str, List[Dict[str, Any]]] = {}

        # Tahap 1: Forward Chaining - Evaluasi setiap aturan terhadap working memory (valid_facts)
        for rule in self.rules:
            conditions = rule["conditions"]

            # Periksa apakah seluruh premis (AND) terpenuhi pada fakta pengguna
            if all(cond in valid_facts for cond in conditions):
                user_cfs = [valid_facts[cond] for cond in conditions]
                min_user_cf = min(user_cfs)
                expert_cf = rule["cf_expert"]
                rule_cf = self.calculate_rule_cf(user_cfs, expert_cf)
                conclusion = rule["conclusion"]

                trace_entry = {
                    "rule_id": rule["id"],
                    "conditions": conditions,
                    "condition_details": [
                        {
                            "fact_id": c,
                            "fact_name": self.facts[c],
                            "user_cf": valid_facts[c]
                        }
                        for c in conditions
                    ],
                    "min_user_cf": min_user_cf,
                    "expert_cf": expert_cf,
                    "rule_cf": rule_cf,
                    "conclusion": conclusion,
                    "description": rule["description"]
                }
                fired_rules.append(trace_entry)

                # Tahap 2: Kombinasi CF apabila beberapa aturan menghasilkan kesimpulan sama
                if conclusion not in hypothesis_scores:
                    hypothesis_scores[conclusion] = rule_cf
                    hypothesis_traces[conclusion] = [{
                        "step": 1,
                        "rule_id": rule["id"],
                        "cf_prev": 0.0,
                        "cf_rule": rule_cf,
                        "cf_after": rule_cf
                    }]
                else:
                    cf_prev = hypothesis_scores[conclusion]
                    cf_after = self.combine_cf(cf_prev, rule_cf)
                    hypothesis_scores[conclusion] = cf_after
                    hypothesis_traces[conclusion].append({
                        "step": len(hypothesis_traces[conclusion]) + 1,
                        "rule_id": rule["id"],
                        "cf_prev": cf_prev,
                        "cf_rule": rule_cf,
                        "cf_after": cf_after
                    })

        # Tangani kasus ketika fakta diisi, tetapi tidak ada satu pun aturan yang seluruh premisnya terpenuhi
        if not fired_rules:
            return {
                "status": "no_match",
                "message": "Tidak ditemukan aturan peminatan yang cocok secara utuh dengan kombinasi minat Anda.",
                "recommendations": [],
                "fired_rules": [],
                "fulfilled_facts": {
                    k: {"description": self.facts[k], "user_cf": v}
                    for k, v in valid_facts.items()
                }
            }

        # Urutkan rekomendasi dari nilai CF tertinggi ke terendah
        sorted_conclusions = sorted(
            hypothesis_scores.items(),
            key=lambda item: item[1],
            reverse=True
        )

        recommendations = []
        for spec_id, final_cf in sorted_conclusions:
            spec_info = self.specializations[spec_id]
            recommendations.append({
                "specialization_id": spec_id,
                "name": spec_info["name"],
                "cf_final": final_cf,
                "percentage": round(final_cf * 100, 2),
                "description": spec_info["description"],
                "recommended_courses": spec_info["recommended_courses"],
                "career_paths": spec_info["career_paths"],
                "calculation_steps": hypothesis_traces[spec_id]
            })

        return {
            "status": "success",
            "message": "Rekomendasi jalur peminatan berhasil dihitung.",
            "recommendations": recommendations,
            "fired_rules": fired_rules,
            "fulfilled_facts": {
                k: {"description": self.facts[k], "user_cf": v}
                for k, v in valid_facts.items()
            }
        }
