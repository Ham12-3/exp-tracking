import { useState } from "react";
import { CheckCircle, XCircle, ArrowRight, Zap, Clock } from "lucide-react";
import { motion } from "framer-motion";
import StatusBadge from "@/components/StatusBadge";

const tabs = ["Pending (3)", "Approved", "Rejected", "All"];

const approvals = [
  {
    id: "apr-001",
    model: "fraud-detector-v2.1",
    from: "Staging",
    to: "Production",
    requester: "Sarah Chen",
    time: "2 hours ago",
    commit: "#a3f2b7c",
    metrics: { Accuracy: "94.2%", F1: "0.91", Latency: "45ms", AUC: "0.96" },
    comparison: "+1.8% accuracy, -12ms latency, +0.02 AUC",
    comparisonColor: "text-[#10B981]",
    badgeColor: "amber",
  },
  {
    id: "apr-002",
    model: "recommendation-v4.0",
    from: "Staging",
    to: "Production",
    requester: "James Wilson",
    time: "5 hours ago",
    commit: "#b7c4e1",
    metrics: { Accuracy: "88.7%", F1: "0.85", Latency: "62ms" },
    comparison: "+0.9% accuracy, +8ms latency",
    comparisonBad: "+8ms latency",
    badgeColor: "amber",
  },
  {
    id: "apr-003",
    model: "text-summarizer-v1.2",
    from: "Development",
    to: "Staging",
    requester: "Abdulhamid",
    time: "1 day ago",
    metrics: { Accuracy: "85.6%", F1: "0.83" },
    autoEligible: true,
    badgeColor: "blue",
  },
];

const decisions = [
  { model: "ner-spacy-v3.1", transition: "Staging → Production", status: "approved", by: "Sarah Chen", date: "2 days ago" },
  { model: "chatbot-gpt-v2.0", transition: "Dev → Staging", status: "approved", by: "James Wilson", date: "3 days ago" },
  { model: "image-class-v5.2", transition: "Staging → Production", status: "rejected", by: "Sarah Chen", date: "5 days ago" },
];

const avatarColors: Record<string, string> = { "Sarah Chen": "#6366F1", "James Wilson": "#3B82F6", Abdulhamid: "#8B5CF6" };

export default function Approvals() {
  const [activeTab, setActiveTab] = useState(0);

  return (
    <motion.div initial={{ opacity: 0 }} animate={{ opacity: 1 }} className="space-y-6">
      <h1 className="text-2xl font-bold tracking-tight">Approval Queue</h1>

      {/* Tabs */}
      <div className="flex border-b border-[#1E293B]">
        {tabs.map((tab, i) => (
          <button
            key={tab}
            onClick={() => setActiveTab(i)}
            className={`px-4 py-2.5 text-sm font-medium transition-colors border-b-2 ${
              activeTab === i ? "text-[#6366F1] border-[#6366F1]" : "text-[#64748B] border-transparent hover:text-[#94A3B8]"
            }`}
          >
            {tab}
          </button>
        ))}
      </div>

      {/* Approval Cards */}
      <div className="space-y-4">
        {approvals.map((a) => (
          <motion.div
            key={a.id}
            initial={{ opacity: 0, y: 10 }}
            animate={{ opacity: 1, y: 0 }}
            className={`bg-[#12121A]/60 backdrop-blur-sm border border-[#1E293B] rounded-xl p-5 border-l-[3px] ${
              a.badgeColor === "amber" ? "border-l-[#F59E0B]" : "border-l-[#3B82F6]"
            }`}
          >
            {/* Header */}
            <div className="flex items-center justify-between mb-3">
              <h3 className="font-semibold">{a.model}</h3>
              <div className="flex items-center gap-2">
                <StatusBadge status={a.from} size="sm" />
                <ArrowRight className="w-3 h-3 text-[#64748B]" />
                <StatusBadge status={a.to} size="sm" />
                {a.autoEligible && (
                  <span className="flex items-center gap-1 px-2.5 py-0.5 bg-[#10B981]/15 text-[#10B981] text-xs rounded-full font-medium">
                    <Zap className="w-3 h-3" /> Auto-approval eligible
                  </span>
                )}
              </div>
            </div>

            {/* Info row */}
            <div className="flex items-center gap-4 mb-3 text-sm">
              <div className="w-6 h-6 rounded-full flex items-center justify-center text-[10px] font-bold text-white" style={{ background: avatarColors[a.requester] ?? "#64748B" }}>
                {a.requester.split(" ").map((n) => n[0]).join("")}
              </div>
              <span className="text-[#94A3B8]">Requested by {a.requester}</span>
              <span className="flex items-center gap-1 text-[#64748B]"><Clock className="w-3 h-3" /> {a.time}</span>
              {a.commit && <span className="text-[#6366F1] text-xs">{a.commit}</span>}
            </div>

            {/* Metrics */}
            <div className="bg-[#0A0A0F]/60 rounded-lg p-3 flex gap-6 mb-3">
              {Object.entries(a.metrics).map(([k, v]) => (
                <div key={k} className="text-center">
                  <p className="text-[10px] text-[#64748B] uppercase">{k}</p>
                  <p className="text-sm font-semibold">{v}</p>
                </div>
              ))}
            </div>

            {/* Comparison */}
            {a.comparison && (
              <p className="text-xs mb-3">
                <span className="text-[#64748B]">vs current production: </span>
                {a.comparisonBad ? (
                  <>
                    <span className="text-[#10B981]">+0.9% accuracy, </span>
                    <span className="text-[#EF4444]">{a.comparisonBad}</span>
                  </>
                ) : (
                  <span className="text-[#10B981]">{a.comparison}</span>
                )}
              </p>
            )}

            {/* Actions */}
            <div className="flex items-center gap-3">
              <input
                placeholder="Add a comment..."
                className="flex-1 bg-[#0A0A0F] border border-[#1E293B] rounded-lg px-3 py-2 text-sm placeholder-[#475569] focus:outline-none focus:border-[#6366F1]"
              />
              <button className="flex items-center gap-1.5 bg-[#10B981] hover:bg-[#059669] text-white px-4 py-2 rounded-lg text-sm font-medium transition-colors">
                <CheckCircle className="w-4 h-4" /> Approve
              </button>
              <button className="flex items-center gap-1.5 border border-[#EF4444] text-[#EF4444] hover:bg-[#EF4444]/10 px-4 py-2 rounded-lg text-sm font-medium transition-colors">
                <XCircle className="w-4 h-4" /> Reject
              </button>
            </div>
          </motion.div>
        ))}
      </div>

      {/* Recent Decisions */}
      <h2 className="text-lg font-semibold mt-8">Recent Decisions</h2>
      <div className="bg-[#12121A]/60 border border-[#1E293B] rounded-xl overflow-hidden">
        <div className="flex px-5 py-3 border-b border-[#1E293B] text-xs font-semibold text-[#64748B] uppercase">
          <span className="w-48">Model</span>
          <span className="w-48">Transition</span>
          <span className="w-28">Decision</span>
          <span className="w-36">Decided By</span>
          <span className="flex-1">Date</span>
        </div>
        {decisions.map((d, i) => (
          <div key={i} className="flex px-5 py-3 border-b border-[#1E293B]/50 text-sm hover:bg-[#1E293B]/20">
            <span className="w-48 font-medium">{d.model}</span>
            <span className="w-48 text-[#94A3B8]">{d.transition}</span>
            <span className="w-28"><StatusBadge status={d.status} /></span>
            <span className="w-36 text-[#94A3B8]">{d.by}</span>
            <span className="flex-1 text-[#64748B]">{d.date}</span>
          </div>
        ))}
      </div>
    </motion.div>
  );
}
