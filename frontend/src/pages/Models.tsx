import { useState } from "react";
import { LayoutGrid, List, MoreHorizontal } from "lucide-react";
import { motion } from "framer-motion";
import StatusBadge from "@/components/StatusBadge";
import { cn } from "@/utils/cn";

interface ModelCard {
  name: string;
  version: string;
  framework: string;
  metrics: Record<string, string>;
  tags?: string[];
}

const columns: { title: string; stage: string; color: string; borderColor: string; models: ModelCard[] }[] = [
  {
    title: "Development",
    stage: "Development",
    color: "#3B82F6",
    borderColor: "border-l-[#3B82F6]",
    models: [
      { name: "text-summarizer", version: "v1.2", framework: "Hugging Face", metrics: { Accuracy: "85.6%", F1: "0.83" } },
      { name: "anomaly-detector", version: "v0.8", framework: "scikit-learn", metrics: { Precision: "87.2%", Recall: "82.1%" } },
      { name: "voice-classifier", version: "v0.3", framework: "PyTorch", metrics: { Accuracy: "78.4%", F1: "0.76" } },
    ],
  },
  {
    title: "Staging",
    stage: "Staging",
    color: "#F59E0B",
    borderColor: "border-l-[#F59E0B]",
    models: [
      { name: "recommendation-v4", version: "v4.0", framework: "TensorFlow", metrics: { Accuracy: "88.7%", F1: "0.85", Latency: "62ms" } },
      { name: "image-classifier", version: "v5.2", framework: "PyTorch", metrics: { Accuracy: "91.2%", F1: "0.88", Latency: "35ms" } },
      { name: "chatbot-gpt", version: "v2.0", framework: "OpenAI", metrics: { Accuracy: "89.1%", F1: "0.86" } },
    ],
  },
  {
    title: "Production",
    stage: "Production",
    color: "#10B981",
    borderColor: "border-l-[#10B981]",
    models: [
      { name: "fraud-detector", version: "v2.1", framework: "PyTorch", metrics: { Accuracy: "94.2%", F1: "0.91", Latency: "45ms" }, tags: ["critical"] },
      { name: "ner-spacy", version: "v3.1", framework: "spaCy", metrics: { Accuracy: "93.4%", F1: "0.92" } },
      { name: "search-ranker", version: "v1.8", framework: "XGBoost", metrics: { NDCG: "0.87", MRR: "0.91" } },
    ],
  },
];

const fwColors: Record<string, string> = {
  PyTorch: "#EE4C2C",
  TensorFlow: "#FF6F00",
  "Hugging Face": "#FFD21E",
  spaCy: "#09A3D5",
  OpenAI: "#10B981",
  XGBoost: "#6366F1",
  "scikit-learn": "#F97316",
};

export default function Models() {
  const [view, setView] = useState<"kanban" | "list">("kanban");

  return (
    <motion.div initial={{ opacity: 0 }} animate={{ opacity: 1 }} className="space-y-6">
      <div className="flex items-center justify-between">
        <h1 className="text-2xl font-bold tracking-tight">Model Registry</h1>
        <div className="flex items-center gap-2 bg-[#1E293B] rounded-lg p-1">
          <button onClick={() => setView("kanban")} className={cn("p-1.5 rounded", view === "kanban" ? "bg-[#6366F1] text-white" : "text-[#64748B]")}>
            <LayoutGrid className="w-4 h-4" />
          </button>
          <button onClick={() => setView("list")} className={cn("p-1.5 rounded", view === "list" ? "bg-[#6366F1] text-white" : "text-[#64748B]")}>
            <List className="w-4 h-4" />
          </button>
        </div>
      </div>

      {/* Kanban Board */}
      <div className="grid grid-cols-3 gap-6">
        {columns.map((col) => (
          <div key={col.stage}>
            <div className="flex items-center gap-2 mb-4">
              <div className="w-3 h-3 rounded-full" style={{ background: col.color }} />
              <h2 className="font-semibold text-sm">{col.title}</h2>
              <span className="text-xs text-[#64748B] bg-[#1E293B] px-2 py-0.5 rounded-full">{col.models.length}</span>
            </div>

            <div className="space-y-3">
              {col.models.map((model) => (
                <motion.div
                  key={model.name}
                  whileHover={{ scale: 1.01 }}
                  className={cn(
                    "bg-[#12121A]/60 backdrop-blur-sm border border-[#1E293B] rounded-xl p-4 border-l-[3px]",
                    col.borderColor,
                  )}
                >
                  <div className="flex items-start justify-between mb-3">
                    <div>
                      <h3 className="text-sm font-semibold">{model.name}</h3>
                      <p className="text-xs text-[#64748B]">{model.version}</p>
                    </div>
                    <button className="text-[#64748B] hover:text-[#94A3B8]">
                      <MoreHorizontal className="w-4 h-4" />
                    </button>
                  </div>

                  <div className="flex items-center gap-2 mb-3">
                    <span
                      className="px-2 py-0.5 rounded text-[10px] font-semibold text-white"
                      style={{ background: fwColors[model.framework] ?? "#64748B" }}
                    >
                      {model.framework}
                    </span>
                    {model.tags?.map((t) => (
                      <span key={t} className="px-2 py-0.5 rounded text-[10px] font-medium bg-[#EF4444]/15 text-[#EF4444]">
                        {t}
                      </span>
                    ))}
                  </div>

                  <div className="flex flex-wrap gap-x-4 gap-y-1">
                    {Object.entries(model.metrics).map(([k, v]) => (
                      <div key={k} className="text-xs">
                        <span className="text-[#64748B]">{k}: </span>
                        <span className="text-[#F8FAFC] font-medium">{v}</span>
                      </div>
                    ))}
                  </div>
                </motion.div>
              ))}
            </div>
          </div>
        ))}
      </div>
    </motion.div>
  );
}
