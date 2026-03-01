import { useState } from "react";
import { Server, Bell, Users, UserPlus, AlertTriangle, Wifi, Save, Trash2 } from "lucide-react";
import { motion } from "framer-motion";

const teamMembers = [
  { name: "Sarah Chen", email: "sarah.chen@company.com", role: "Admin", color: "#6366F1", roleColor: "text-[#6366F1] bg-[#6366F1]/15" },
  { name: "James Wilson", email: "james.wilson@company.com", role: "ML Engineer", color: "#3B82F6", roleColor: "text-[#10B981] bg-[#10B981]/15" },
  { name: "Abdulhamid", email: "abdulhamid@company.com", role: "Data Scientist", color: "#8B5CF6", roleColor: "text-[#F59E0B] bg-[#F59E0B]/15" },
];

function Toggle({ defaultOn = true }: { defaultOn?: boolean }) {
  const [on, setOn] = useState(defaultOn);
  return (
    <button
      onClick={() => setOn(!on)}
      className={`relative w-11 h-6 rounded-full transition-colors ${on ? "bg-[#6366F1]" : "bg-[#334155]"}`}
    >
      <span className={`absolute top-1 w-4 h-4 rounded-full transition-transform ${on ? "translate-x-[22px] bg-white" : "translate-x-1 bg-[#94A3B8]"}`} />
    </button>
  );
}

function FormField({ label, value }: { label: string; value: string }) {
  return (
    <div className="flex-1 space-y-1.5">
      <label className="text-sm font-medium text-[#94A3B8]">{label}</label>
      <input
        defaultValue={value}
        className="w-full bg-[#0A0A0F] border border-[#1E293B] rounded-lg px-3 py-2.5 text-sm focus:outline-none focus:border-[#6366F1]"
      />
    </div>
  );
}

export default function Settings() {
  return (
    <motion.div initial={{ opacity: 0 }} animate={{ opacity: 1 }} className="space-y-6 max-w-4xl">
      <div>
        <h1 className="text-2xl font-bold tracking-tight">Settings</h1>
        <p className="text-sm text-[#64748B] mt-1">Configure your MLFlow Hub instance and preferences</p>
      </div>

      {/* Connection */}
      <div className="bg-[#12121A]/60 border border-[#1E293B] rounded-xl p-6 space-y-5">
        <div className="flex items-center gap-3">
          <Server className="w-5 h-5 text-[#6366F1]" />
          <h2 className="font-semibold">MLflow Connection</h2>
          <span className="flex items-center gap-1.5 px-2.5 py-0.5 bg-[#10B981]/15 text-[#10B981] text-xs rounded-full font-medium">
            <span className="w-2 h-2 rounded-full bg-[#10B981]" /> Connected
          </span>
        </div>
        <div className="flex gap-4">
          <FormField label="Tracking URI" value="http://localhost:5000" />
          <FormField label="Artifact Store" value="s3://mlflow-artifacts" />
        </div>
        <div className="flex gap-4">
          <FormField label="Backend Store" value="postgresql://localhost/mlflow" />
          <FormField label="Default Experiment" value="Default" />
        </div>
        <div className="flex justify-end gap-3">
          <button className="flex items-center gap-2 px-4 py-2 border border-[#1E293B] text-[#94A3B8] rounded-lg text-sm hover:bg-[#1E293B] transition-colors">
            <Wifi className="w-4 h-4" /> Test Connection
          </button>
          <button className="flex items-center gap-2 px-4 py-2 bg-[#6366F1] text-white rounded-lg text-sm font-medium hover:bg-[#5558E6] transition-colors">
            <Save className="w-4 h-4" /> Save Changes
          </button>
        </div>
      </div>

      {/* Notifications */}
      <div className="bg-[#12121A]/60 border border-[#1E293B] rounded-xl p-6 space-y-5">
        <div className="flex items-center gap-3">
          <Bell className="w-5 h-5 text-[#6366F1]" />
          <h2 className="font-semibold">Notifications</h2>
        </div>
        {[
          { label: "Approval Requests", desc: "Get notified when a model needs approval", on: true },
          { label: "Experiment Completion", desc: "Get notified when experiments finish running", on: true },
          { label: "Model Stage Changes", desc: "Get notified when models change stages", on: false },
          { label: "Weekly Summary", desc: "Receive a weekly digest of experiment results", on: true },
        ].map((item) => (
          <div key={item.label} className="flex items-center justify-between">
            <div>
              <p className="text-sm font-medium">{item.label}</p>
              <p className="text-xs text-[#64748B]">{item.desc}</p>
            </div>
            <Toggle defaultOn={item.on} />
          </div>
        ))}
      </div>

      {/* Team */}
      <div className="bg-[#12121A]/60 border border-[#1E293B] rounded-xl p-6 space-y-5">
        <div className="flex items-center justify-between">
          <div className="flex items-center gap-3">
            <Users className="w-5 h-5 text-[#6366F1]" />
            <h2 className="font-semibold">Team Members</h2>
          </div>
          <button className="flex items-center gap-2 px-3 py-1.5 bg-[#6366F1]/15 text-[#6366F1] rounded-lg text-sm font-medium hover:bg-[#6366F1]/25 transition-colors">
            <UserPlus className="w-4 h-4" /> Invite Member
          </button>
        </div>
        {teamMembers.map((m) => (
          <div key={m.email} className="flex items-center justify-between py-2">
            <div className="flex items-center gap-3">
              <div className="w-9 h-9 rounded-full flex items-center justify-center text-xs font-bold text-white" style={{ background: m.color }}>
                {m.name.split(" ").map((n) => n[0]).join("")}
              </div>
              <div>
                <p className="text-sm font-medium">{m.name}</p>
                <p className="text-xs text-[#64748B]">{m.email}</p>
              </div>
            </div>
            <span className={`px-2.5 py-0.5 rounded-full text-xs font-medium ${m.roleColor}`}>{m.role}</span>
          </div>
        ))}
      </div>

      {/* Danger Zone */}
      <div className="bg-[#12121A]/60 border border-[#EF4444]/30 rounded-xl p-6 space-y-5">
        <div className="flex items-center gap-3">
          <AlertTriangle className="w-5 h-5 text-[#EF4444]" />
          <h2 className="font-semibold text-[#EF4444]">Danger Zone</h2>
        </div>
        <div className="flex items-center justify-between">
          <div>
            <p className="text-sm font-medium">Reset All Experiments</p>
            <p className="text-xs text-[#64748B]">Delete all experiments and their associated data permanently</p>
          </div>
          <button className="px-4 py-2 border border-[#EF4444] text-[#EF4444] rounded-lg text-sm font-medium hover:bg-[#EF4444]/10 transition-colors">
            Reset All
          </button>
        </div>
        <div className="flex items-center justify-between">
          <div>
            <p className="text-sm font-medium">Delete All Models</p>
            <p className="text-xs text-[#64748B]">Remove all registered models from the registry</p>
          </div>
          <button className="flex items-center gap-2 px-4 py-2 bg-[#EF4444] text-white rounded-lg text-sm font-medium hover:bg-[#DC2626] transition-colors">
            <Trash2 className="w-4 h-4" /> Delete All
          </button>
        </div>
      </div>
    </motion.div>
  );
}
