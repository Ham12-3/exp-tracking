import { type LucideIcon, TrendingUp, TrendingDown } from "lucide-react";
import { motion } from "framer-motion";
import { cn } from "@/utils/cn";

interface KPICardProps {
  title: string;
  value: string;
  change: string;
  trend: "up" | "down";
  icon: LucideIcon;
  iconColor?: string;
}

export default function KPICard({ title, value, change, trend, icon: Icon, iconColor = "#6366F1" }: KPICardProps) {
  return (
    <motion.div
      initial={{ opacity: 0, y: 20 }}
      animate={{ opacity: 1, y: 0 }}
      className="bg-[#12121A]/60 backdrop-blur-sm border border-[#1E293B] rounded-xl p-5 flex-1 min-w-[200px]"
    >
      <div className="flex items-center justify-between mb-3">
        <span className="text-sm text-[#64748B]">{title}</span>
        <div className="w-9 h-9 rounded-lg flex items-center justify-center" style={{ backgroundColor: `${iconColor}20` }}>
          <Icon className="w-[18px] h-[18px]" style={{ color: iconColor }} />
        </div>
      </div>
      <p className="text-2xl font-bold mb-1">{value}</p>
      <div className={cn("flex items-center gap-1 text-xs font-medium", trend === "up" ? "text-[#10B981]" : "text-[#EF4444]")}>
        {trend === "up" ? <TrendingUp className="w-3 h-3" /> : <TrendingDown className="w-3 h-3" />}
        <span>{change}</span>
      </div>
    </motion.div>
  );
}
