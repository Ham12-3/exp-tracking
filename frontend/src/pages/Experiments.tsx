import { useState } from "react";
import { Plus, Search, ChevronDown, ChevronRight, Tag, Play, Trash2 } from "lucide-react";
import { motion, AnimatePresence } from "framer-motion";
import StatusBadge from "@/components/StatusBadge";

const experiments = [
  { id: "1", name: "fraud-detection-lstm", status: "RUNNING", accuracy: "94.2%", f1: "0.91", loss: "0.058", framework: "PyTorch", runs: 47, date: "2 min ago", params: { lr: "0.001", epochs: "50", batch: "32", optimizer: "Adam" } },
  { id: "2", name: "recommendation-engine-v4", status: "FINISHED", accuracy: "88.7%", f1: "0.85", loss: "0.112", framework: "TensorFlow", runs: 31, date: "1 hour ago", params: { lr: "0.0005", epochs: "100", batch: "64", optimizer: "SGD" } },
  { id: "3", name: "text-summarizer-bert", status: "FAILED", accuracy: "85.6%", f1: "0.83", loss: "0.147", framework: "Hugging Face", runs: 18, date: "2 hours ago", params: { lr: "2e-5", epochs: "3", batch: "16", optimizer: "AdamW" } },
  { id: "4", name: "image-classifier-resnet", status: "FINISHED", accuracy: "91.2%", f1: "0.88", loss: "0.089", framework: "PyTorch", runs: 52, date: "5 hours ago", params: { lr: "0.01", epochs: "30", batch: "128", optimizer: "SGD" } },
  { id: "5", name: "ner-spacy-transformer", status: "FINISHED", accuracy: "93.4%", f1: "0.92", loss: "0.066", framework: "spaCy", runs: 24, date: "8 hours ago", params: { lr: "0.001", epochs: "20", batch: "32", optimizer: "Adam" } },
  { id: "6", name: "chatbot-gpt-finetune", status: "RUNNING", accuracy: "89.1%", f1: "0.86", loss: "0.109", framework: "OpenAI", runs: 12, date: "12 hours ago", params: { lr: "1e-5", epochs: "5", batch: "8", optimizer: "AdamW" } },
  { id: "7", name: "sentiment-analysis-rnn", status: "FINISHED", accuracy: "87.3%", f1: "0.84", loss: "0.127", framework: "PyTorch", runs: 36, date: "1 day ago", params: { lr: "0.002", epochs: "25", batch: "64", optimizer: "Adam" } },
  { id: "8", name: "object-detection-yolo", status: "FINISHED", accuracy: "90.8%", f1: "0.87", loss: "0.092", framework: "PyTorch", runs: 29, date: "2 days ago", params: { lr: "0.001", epochs: "80", batch: "16", optimizer: "SGD" } },
];

const filters = ["All Frameworks", "PyTorch", "TensorFlow", "Hugging Face", "spaCy"];

export default function Experiments() {
  const [expandedId, setExpandedId] = useState<string | null>(null);
  const [search, setSearch] = useState("");
  const [activeFilter, setActiveFilter] = useState("All Frameworks");

  const filtered = experiments.filter(
    (e) =>
      e.name.toLowerCase().includes(search.toLowerCase()) &&
      (activeFilter === "All Frameworks" || e.framework === activeFilter),
  );

  return (
    <motion.div initial={{ opacity: 0 }} animate={{ opacity: 1 }} className="space-y-6">
      <div className="flex items-center justify-between">
        <h1 className="text-2xl font-bold tracking-tight">Experiments</h1>
        <button className="flex items-center gap-2 bg-[#6366F1] hover:bg-[#5558E6] text-white px-4 py-2 rounded-lg text-sm font-medium transition-colors">
          <Plus className="w-4 h-4" /> New Experiment
        </button>
      </div>

      {/* Filters */}
      <div className="bg-[#12121A]/60 backdrop-blur-sm border border-[#1E293B] rounded-xl p-4 flex items-center gap-4">
        <div className="relative flex-1 max-w-sm">
          <Search className="absolute left-3 top-1/2 -translate-y-1/2 w-4 h-4 text-[#64748B]" />
          <input
            value={search}
            onChange={(e) => setSearch(e.target.value)}
            placeholder="Search experiments..."
            className="w-full bg-[#0A0A0F] border border-[#1E293B] rounded-lg pl-10 pr-4 py-2 text-sm text-[#F8FAFC] placeholder-[#475569] focus:outline-none focus:border-[#6366F1]"
          />
        </div>
        <div className="flex gap-2">
          {filters.map((f) => (
            <button
              key={f}
              onClick={() => setActiveFilter(f)}
              className={`px-3 py-1.5 rounded-lg text-xs font-medium transition-colors ${
                activeFilter === f ? "bg-[#6366F1] text-white" : "bg-[#1E293B] text-[#94A3B8] hover:bg-[#334155]"
              }`}
            >
              {f}
            </button>
          ))}
        </div>
      </div>

      {/* Table */}
      <div className="bg-[#12121A]/60 backdrop-blur-sm border border-[#1E293B] rounded-xl overflow-hidden">
        {/* Header */}
        <div className="flex items-center px-5 py-3 border-b border-[#1E293B] text-xs font-semibold text-[#64748B] uppercase tracking-wider">
          <span className="w-8" />
          <span className="flex-1">Experiment</span>
          <span className="w-24 text-center">Status</span>
          <span className="w-20 text-right">Accuracy</span>
          <span className="w-16 text-right">F1</span>
          <span className="w-16 text-right">Loss</span>
          <span className="w-16 text-right">Runs</span>
          <span className="w-24 text-right">Last Run</span>
        </div>

        {/* Rows */}
        {filtered.map((exp) => (
          <div key={exp.id}>
            <div
              onClick={() => setExpandedId(expandedId === exp.id ? null : exp.id)}
              className="flex items-center px-5 py-3 border-b border-[#1E293B]/50 hover:bg-[#1E293B]/30 cursor-pointer transition-colors"
            >
              <span className="w-8">
                {expandedId === exp.id ? <ChevronDown className="w-4 h-4 text-[#64748B]" /> : <ChevronRight className="w-4 h-4 text-[#64748B]" />}
              </span>
              <span className="flex-1 text-sm font-medium">{exp.name}</span>
              <span className="w-24 text-center"><StatusBadge status={exp.status} /></span>
              <span className="w-20 text-right text-sm text-[#94A3B8]">{exp.accuracy}</span>
              <span className="w-16 text-right text-sm text-[#94A3B8]">{exp.f1}</span>
              <span className="w-16 text-right text-sm text-[#94A3B8]">{exp.loss}</span>
              <span className="w-16 text-right text-sm text-[#64748B]">{exp.runs}</span>
              <span className="w-24 text-right text-xs text-[#64748B]">{exp.date}</span>
            </div>

            <AnimatePresence>
              {expandedId === exp.id && (
                <motion.div
                  initial={{ height: 0, opacity: 0 }}
                  animate={{ height: "auto", opacity: 1 }}
                  exit={{ height: 0, opacity: 0 }}
                  className="overflow-hidden border-b border-[#1E293B]/50"
                >
                  <div className="px-5 py-4 bg-[#0A0A0F]/50 flex gap-6">
                    {/* Params */}
                    <div className="flex-1">
                      <h4 className="text-xs font-semibold text-[#64748B] uppercase mb-2">Parameters</h4>
                      <div className="grid grid-cols-2 gap-2">
                        {Object.entries(exp.params).map(([k, v]) => (
                          <div key={k} className="bg-[#1E293B]/50 rounded px-3 py-1.5 text-xs">
                            <span className="text-[#64748B]">{k}:</span> <span className="text-[#F8FAFC]">{v}</span>
                          </div>
                        ))}
                      </div>
                    </div>
                    {/* Tags & Actions */}
                    <div className="w-48 space-y-3">
                      <div>
                        <h4 className="text-xs font-semibold text-[#64748B] uppercase mb-2">Tags</h4>
                        <div className="flex flex-wrap gap-1">
                          <span className="inline-flex items-center gap-1 px-2 py-0.5 bg-[#6366F1]/15 text-[#6366F1] rounded text-xs"><Tag className="w-3 h-3" />{exp.framework}</span>
                          <span className="px-2 py-0.5 bg-[#1E293B] text-[#94A3B8] rounded text-xs">v{exp.runs}</span>
                        </div>
                      </div>
                      <div className="flex gap-2">
                        <button className="flex items-center gap-1 px-3 py-1.5 bg-[#10B981] text-white rounded-lg text-xs font-medium"><Play className="w-3 h-3" />Run</button>
                        <button className="flex items-center gap-1 px-3 py-1.5 border border-[#EF4444] text-[#EF4444] rounded-lg text-xs font-medium"><Trash2 className="w-3 h-3" />Delete</button>
                      </div>
                    </div>
                  </div>
                </motion.div>
              )}
            </AnimatePresence>
          </div>
        ))}
      </div>

      <div className="text-sm text-[#64748B]">Showing 1-{filtered.length} of 156 experiments</div>
    </motion.div>
  );
}
