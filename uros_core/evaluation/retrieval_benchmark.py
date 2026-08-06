import json
import yaml
from pathlib import Path
from datetime import datetime
from uros_core.utils.page_mapper import PageMapper
from uros_core.hybrid_search.hybrid_retriever import HybridRetriever

class AdvancedScientificBenchmark:
    def __init__(self, retriever, config_path="uros_core/config/benchmark_data.yaml"):
        self.retriever = retriever
        self.config_path = config_path
        self.mapper = PageMapper()
        self._load_data()

    def _load_data(self):
        with open(self.config_path, 'r', encoding='utf-8') as f:
            data = yaml.safe_load(f)
            self.doc_id = data.get("document_id", "UNKNOWN")
            self.benchmark_data = data["questions"]

    def run_evaluation(self, top_k: int = 5):
        print(f"\n📊 بدء البنشمارك العلمي المتقدم (Multi-Evidence) للوثيقة {self.doc_id}...\n")

        report = {
            "metadata": {
                "timestamp": datetime.now().isoformat(),
                "top_k_evaluated": top_k,
                "document_id": self.doc_id,
                "evaluation_protocol": "Primary_and_Supporting_Weighted_Hits"
            },
            "detailed_results": [],
            "overall_metrics": {}
        }

        total_queries = len(self.benchmark_data)
        hit_primary_count = 0
        hit_support_only_count = 0
        total_mrr = 0.0

        for item in self.benchmark_data:
            q_id = item["id"]
            query = item["query"]
            q_type = item["type"]

            print(f"🧪 [{q_id} | {q_type}]: {query}")

            # 1. تحويل الصفحات المطبوعة إلى صفحات النظام (Logical Mapping)
            sys_primary = self.mapper.printed_to_logical(self.doc_id, item.get("primary_gold", []))
            sys_support = self.mapper.printed_to_logical(self.doc_id, item.get("supporting_gold", []))

            # 2. الاسترجاع الفعلي
            results = self.retriever.search(query, top_k=top_k)
            retrieved_docs = results["documents"][0]
            retrieved_metas = results["metadatas"][0]

            hit_primary = False
            hit_support = False
            primary_rank = -1
            support_ranks = []
            retrieved_logical_pages = []

            # 3. المطابقة والتقييم التفصيلي
            for rank, meta in enumerate(retrieved_metas, start=1):
                logical_page = meta.get("logical_page", -1)
                retrieved_logical_pages.append(logical_page)

                if logical_page in sys_primary:
                    hit_primary = True
                    if primary_rank == -1:
                        primary_rank = rank
                elif logical_page in sys_support:
                    hit_support = True
                    support_ranks.append(rank)

            # 4. حساب سكور MRR الموزون (Weighted MRR)
            mrr_score = 0.0
            status_msg = "❌ فشل"

            if hit_primary:
                mrr_score = 1.0 / primary_rank
                hit_primary_count += 1
                status_msg = f"✅ إصابة مباشرة (Primary) في المركز {primary_rank}"
            elif hit_support:
                # الدليل الداعم يحصل على نصف الوزن فقط
                mrr_score = 0.5 * (1.0 / support_ranks[0])
                hit_support_only_count += 1
                status_msg = f"⚠️ إصابة داعمة (Support) في المركز {support_ranks[0]}"

            total_mrr += mrr_score

            print(f"   └─ النتيجة: {status_msg} | سكور: {mrr_score:.2f}\n")

            # توثيق النتائج
            report["detailed_results"].append({
                "question_id": q_id,
                "query": query,
                "type": q_type,
                "mapped_primary_gold": sys_primary,
                "mapped_support_gold": sys_support,
                "retrieved_pages": retrieved_logical_pages,
                "hit_primary": hit_primary,
                "hit_support": hit_support,
                "weighted_mrr": mrr_score
            })

        # 5. تجميع الإحصائيات النهائية
        report["overall_metrics"] = {
            "total_questions": total_queries,
            "primary_hit_rate": round(hit_primary_count / total_queries, 3),
            "support_only_hit_rate": round(hit_support_only_count / total_queries, 3),
            "overall_success_rate": round((hit_primary_count + hit_support_only_count) / total_queries, 3),
            "weighted_mrr_at_k": round(total_mrr / total_queries, 3)
        }

        print("=================================================================")
        print("🏆 التقرير الكمي (Multi-Evidence Protocol):")
        print("=================================================================")
        print(f"🎯 نسبة الإصابة المباشرة (Primary Hit Rate) : {report['overall_metrics']['primary_hit_rate']*100:.1f}%")
        print(f"🧩 نسبة الإصابة الداعمة (Support Hit Rate)  : {report['overall_metrics']['support_only_hit_rate']*100:.1f}%")
        print(f"🥇 جودة الترتيب الموزون (Weighted MRR@{top_k}) : {report['overall_metrics']['weighted_mrr_at_k']:.3f}")
        print("=================================================================")

        # حفظ التقرير
        report_dir = Path("eval_results")
        report_dir.mkdir(exist_ok=True)
        report_path = report_dir / f"advanced_eval_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"

        with open(report_path, 'w', encoding='utf-8') as f:
            json.dump(report, f, ensure_ascii=False, indent=4)
        print(f"💾 تم حفظ التقرير المفصل في: {report_path.name}")

if __name__ == "__main__":
    current_retriever = HybridRetriever()
    benchmark = AdvancedScientificBenchmark(retriever=current_retriever)
    benchmark.run_evaluation(top_k=5)