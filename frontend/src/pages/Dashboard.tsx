import { FlaskConical, Box, ShieldCheck, Target, Clock, CheckCircle, AlertTriangle, XCircle } from "lucide-react";
import { motion } from "framer-motion";
import { PieChart, Pie, Cell, ResponsiveContainer, Tooltip } from "recharts";
import KPICard from "@/components/KPICard";
import StatusBadge from "@/components/StatusBadge";

const kpis = [
  { title: "Total Experiments", value: "1,247", change: "+12.5% from last month", trend: "up" as const, icon: FlaskConical, iconColor: "#6366F1" },
  { title: "Active Models", value: "89", change: "+3 new this week", trend: "up" as const, icon: Box, iconColor: "#3B82F6" },
  { title: "Pending Approvals", value: "3", change: "2 urgent", trend: "down" as const, icon: ShieldCheck, iconColor: "#F59E0B" },
  { title: "Avg. Accuracy", value: "94.2%", change: "+0.8% improvement", trend: "up" as const, icon: Target, iconColor: "#10B981" },
];

const experiments = [
  { name: "fraud-detection-lstm", status: "RUNNING", accuracy: "94.2%", f1: "0.91", date: "2 min ago" },
  { name: "recommendation-engine-v4", status: "FINISHED", accuracy: "88.7%", f1: "0.85", date: "1 hour ago" },
  { name: "text-summarizer-bert", status: "FAILED", accuracy: "85.6%", f1: "0.83", date: "2 hours ago" },
  { name: "image-classifier-resnet", status: "FINISHED", accuracy: "91.2%", f1: "0.88", date: "5 hours ago" },
  { name: "ner-spacy-transformer", status: "FINISHED", accuracy: "93.4%", f1: "0.92", date: "8 hours ago" },
  { name: "chatbot-gpt-finetune", status: "RUNNING", accuracy: "89.1%", f1: "0.86", date: "12 hours ago" },
];

const donutData = [
  { name: "Production", value: 34, color: "#10B981" },
  { name: "Staging", value: 28, color: "#F59E0B" },
  { name: "Development", value: 22, color: "#3B82F6" },
  { name: "Archived", value: 5, color: "#64748B" },
];

const activities = [
  { icon: CheckCircle, color: "text-[#10B981]", msg: "fraud-detection-lstm completed run #847", time: "2 min ago" },
  { icon: Box, color: "text-[#3B82F6]", msg: "recommendation-v4.0 promoted to Staging", time: "15 min ago" },
  { icon: Box, color: "text-[#6366F1]", msg: "text-summarizer-v1.2 registered", time: "1 hour ago" },
  { icon: AlertTriangle, color: "text-[#F59E0B]", msg: "image-classifier-v5.1 accuracy dropped", time: "2 hours ago" },
  { icon: XCircle, color: "text-[#EF4444]", msg: "ner-spacy training failed on run #234", time: "3 hours ago" },
];

export default function Dashboard() {
  return (
    <motion.div initial={{ opacity: 0 }} animate={{ opacity: 1 }} className="space-y-6">
      <h1 className="text-2xl font-bold tracking-tight">Dashboard</h1>

      {/* KPI Row */}
      <div className="flex gap-4">
        {kpis.map((kpi) => (
          <KPICard key={kpi.title} {...kpi} />
        ))}
      </div>

      <div className="grid grid-cols-3 gap-6">
        {/* Recent Experiments Table */}
        <div className="col-span-2 bg-[#12121A]/60 backdrop-blur-sm border border-[#1E293B] rounded-xl">
          <div className="px-5 py-4 border-b border-[#1E293B]">
            <h2 className="font-semibold">Recent Experiments</h2>
          </div>
          <div className="divide-y divide-[#1E293B]">
            {experiments.map((exp) => (
              <div key={exp.name} className="flex items-center px-5 py-3 hover:bg-[#1E293B]/30 transition-colors">
                <span className="flex-1 text-sm font-medium">{exp.name}</span>
                <StatusBadge status={exp.status} />
                <span className="w-20 text-right text-sm text-[#94A3B8]">{exp.accuracy}</span>
                <span className="w-16 text-right text-sm text-[#94A3B8]">{exp.f1}</span>
                <span className="w-24 text-right text-xs text-[#64748B]">{exp.date}</span>
              </div>
            ))}
          </div>
        </div>

        {/* Right column */}
        <div className="space-y-6">
          {/* Donut Chart */}
          <div className="bg-[#12121A]/60 backdrop-blur-sm border border-[#1E293B] rounded-xl p-5">
            <h2 className="font-semibold mb-4">Model Distribution</h2>
            <ResponsiveContainer width="100%" height={180}>
              <PieChart>
                <Pie data={donutData} cx="50%" cy="50%" innerRadius={50} outerRadius={75} dataKey="value" strokeWidth={0}>
                  {donutData.map((entry) => (
                    <Cell key={entry.name} fill={entry.color} />
                  ))}
                </Pie>
                <Tooltip contentStyle={{ background: "#1E293B", border: "1px solid #334155", borderRadius: 8, fontSize: 12 }} />
              </PieChart>
            </ResponsiveContainer>
            <div className="flex flex-wrap gap-3 mt-3">
              {donutData.map((d) => (
                <div key={d.name} className="flex items-center gap-1.5 text-xs text-[#94A3B8]">
                  <div className="w-2.5 h-2.5 rounded-full" style={{ background: d.color }} />
                  {d.name} ({d.value})
                </div>
              ))}
            </div>
          </div>

          {/* Activity Feed */}
          <div className="bg-[#12121A]/60 backdrop-blur-sm border border-[#1E293B] rounded-xl p-5">
            <h2 className="font-semibold mb-4">Recent Activity</h2>
            <div className="space-y-3">
              {activities.map((a, i) => (
                <div key={i} className="flex items-start gap-3">
                  <a.icon className={`w-4 h-4 mt-0.5 shrink-0 ${a.color}`} />
                  <div className="flex-1 min-w-0">
                    <p className="text-sm text-[#94A3B8] leading-snug">{a.msg}</p>
                    <p className="text-xs text-[#64748B] mt-0.5 flex items-center gap-1">
                      <Clock className="w-3 h-3" /> {a.time}
                    </p>
                  </div>
                </div>
              ))}
            </div>
          </div>
        </div>
      </div>
    </motion.div>
  );
}
