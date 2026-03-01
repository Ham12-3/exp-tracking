import { motion } from "framer-motion";
import { BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer, LineChart, Line, Legend } from "recharts";
import { CheckCircle } from "lucide-react";

const barData = [
  { name: "Accuracy", modelA: 94.2, modelB: 88.7 },
  { name: "F1 Score", modelA: 91, modelB: 85 },
  { name: "Precision", modelA: 93.1, modelB: 87.4 },
  { name: "Recall", modelA: 89.5, modelB: 83.2 },
  { name: "AUC", modelA: 96, modelB: 91 },
];

const lossData = Array.from({ length: 50 }, (_, i) => ({
  epoch: i + 1,
  modelA: 0.5 * Math.exp(-0.06 * i) + 0.05 + Math.random() * 0.01,
  modelB: 0.6 * Math.exp(-0.04 * i) + 0.1 + Math.random() * 0.015,
}));

const configDiff = [
  { param: "learning_rate", modelA: "0.001", modelB: "0.0005", changed: true },
  { param: "epochs", modelA: "50", modelB: "100", changed: true },
  { param: "batch_size", modelA: "32", modelB: "64", changed: true },
  { param: "optimizer", modelA: "Adam", modelB: "SGD", changed: true },
  { param: "dropout", modelA: "0.3", modelB: "0.3", changed: false },
  { param: "hidden_layers", modelA: "[256, 128]", modelB: "[256, 128]", changed: false },
  { param: "activation", modelA: "ReLU", modelB: "GELU", changed: true },
];

const tooltipStyle = { background: "#1E293B", border: "1px solid #334155", borderRadius: 8, fontSize: 12, color: "#F8FAFC" };

export default function Comparison() {
  return (
    <motion.div initial={{ opacity: 0 }} animate={{ opacity: 1 }} className="space-y-6">
      <h1 className="text-2xl font-bold tracking-tight">Model Comparison</h1>

      {/* Model selectors */}
      <div className="flex gap-4">
        <div className="flex-1 bg-[#12121A]/60 border border-[#6366F1]/40 rounded-xl p-4 flex items-center gap-3">
          <div className="w-10 h-10 rounded-lg bg-[#6366F1]/20 flex items-center justify-center text-[#6366F1] font-bold text-sm">A</div>
          <div>
            <p className="font-semibold text-sm">fraud-detector v2.1</p>
            <p className="text-xs text-[#64748B]">Production - PyTorch</p>
          </div>
        </div>
        <div className="flex-1 bg-[#12121A]/60 border border-[#3B82F6]/40 rounded-xl p-4 flex items-center gap-3">
          <div className="w-10 h-10 rounded-lg bg-[#3B82F6]/20 flex items-center justify-center text-[#3B82F6] font-bold text-sm">B</div>
          <div>
            <p className="font-semibold text-sm">recommendation-v4 v4.0</p>
            <p className="text-xs text-[#64748B]">Staging - TensorFlow</p>
          </div>
        </div>
      </div>

      <div className="grid grid-cols-2 gap-6">
        {/* Bar chart */}
        <div className="bg-[#12121A]/60 border border-[#1E293B] rounded-xl p-5">
          <h2 className="font-semibold mb-4">Metric Comparison</h2>
          <ResponsiveContainer width="100%" height={280}>
            <BarChart data={barData} barGap={4}>
              <CartesianGrid strokeDasharray="3 3" stroke="#1E293B" />
              <XAxis dataKey="name" tick={{ fill: "#64748B", fontSize: 11 }} />
              <YAxis tick={{ fill: "#64748B", fontSize: 11 }} />
              <Tooltip contentStyle={tooltipStyle} />
              <Bar dataKey="modelA" fill="#6366F1" radius={[4, 4, 0, 0]} name="Model A" />
              <Bar dataKey="modelB" fill="#3B82F6" radius={[4, 4, 0, 0]} name="Model B" />
            </BarChart>
          </ResponsiveContainer>
          {/* Delta row */}
          <div className="mt-3 flex gap-2 text-xs">
            {barData.map((d) => (
              <div key={d.name} className="flex-1 text-center">
                <span className={d.modelA > d.modelB ? "text-[#10B981]" : "text-[#EF4444]"}>
                  {d.modelA > d.modelB ? "+" : ""}{(d.modelA - d.modelB).toFixed(1)}
                </span>
              </div>
            ))}
          </div>
        </div>

        {/* Config diff */}
        <div className="bg-[#12121A]/60 border border-[#1E293B] rounded-xl p-5">
          <h2 className="font-semibold mb-4">Configuration Diff</h2>
          <div className="border border-[#1E293B] rounded-lg overflow-hidden">
            <div className="flex px-4 py-2 bg-[#0A0A0F] text-xs font-semibold text-[#64748B] uppercase">
              <span className="flex-1">Parameter</span>
              <span className="w-28 text-right">Model A</span>
              <span className="w-28 text-right">Model B</span>
            </div>
            {configDiff.map((row) => (
              <div key={row.param} className={`flex px-4 py-2 text-sm border-t border-[#1E293B] ${row.changed ? "bg-[#F59E0B]/5" : ""}`}>
                <span className="flex-1 text-[#94A3B8]">{row.param}</span>
                <span className="w-28 text-right text-[#F8FAFC]">{row.modelA}</span>
                <span className={`w-28 text-right ${row.changed ? "text-[#F59E0B] font-medium" : "text-[#F8FAFC]"}`}>{row.modelB}</span>
              </div>
            ))}
          </div>
        </div>

        {/* Loss curves */}
        <div className="bg-[#12121A]/60 border border-[#1E293B] rounded-xl p-5">
          <h2 className="font-semibold mb-4">Training Loss Curves</h2>
          <ResponsiveContainer width="100%" height={280}>
            <LineChart data={lossData}>
              <CartesianGrid strokeDasharray="3 3" stroke="#1E293B" />
              <XAxis dataKey="epoch" tick={{ fill: "#64748B", fontSize: 11 }} />
              <YAxis tick={{ fill: "#64748B", fontSize: 11 }} />
              <Tooltip contentStyle={tooltipStyle} />
              <Legend />
              <Line type="monotone" dataKey="modelA" stroke="#6366F1" strokeWidth={2} dot={false} name="Model A" />
              <Line type="monotone" dataKey="modelB" stroke="#3B82F6" strokeWidth={2} dot={false} name="Model B" />
            </LineChart>
          </ResponsiveContainer>
        </div>

        {/* Recommendation */}
        <div className="bg-[#12121A]/60 border border-[#10B981]/30 rounded-xl p-5 flex flex-col">
          <h2 className="font-semibold mb-4">Recommendation</h2>
          <div className="flex-1 flex flex-col items-center justify-center text-center gap-4">
            <div className="w-16 h-16 rounded-full bg-[#10B981]/20 flex items-center justify-center">
              <CheckCircle className="w-8 h-8 text-[#10B981]" />
            </div>
            <div>
              <p className="text-lg font-bold text-[#10B981]">Model A Recommended</p>
              <p className="text-sm text-[#94A3B8] mt-1">fraud-detector v2.1 outperforms across 4/5 metrics</p>
            </div>
            <div className="bg-[#0A0A0F]/60 rounded-lg p-4 w-full text-left space-y-2 text-sm">
              <p className="text-[#10B981]">+5.5% accuracy, +6.0 F1 score</p>
              <p className="text-[#10B981]">+5.7% precision, +6.3% recall</p>
              <p className="text-[#10B981]">+5.0 AUC score</p>
              <p className="text-[#94A3B8] text-xs mt-2">Faster convergence with lower final loss</p>
            </div>
          </div>
        </div>
      </div>
    </motion.div>
  );
}
