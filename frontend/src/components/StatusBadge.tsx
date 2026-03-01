import { cn } from "@/utils/cn";
import type { Stage, ApprovalStatus } from "@/types";

const stageColors: Record<string, { bg: string; text: string }> = {
  Development: { bg: "bg-[#3B82F6]/15", text: "text-[#3B82F6]" },
  Staging: { bg: "bg-[#F59E0B]/15", text: "text-[#F59E0B]" },
  Production: { bg: "bg-[#10B981]/15", text: "text-[#10B981]" },
  Archived: { bg: "bg-[#64748B]/15", text: "text-[#64748B]" },
  approved: { bg: "bg-[#10B981]/15", text: "text-[#10B981]" },
  rejected: { bg: "bg-[#EF4444]/15", text: "text-[#EF4444]" },
  pending: { bg: "bg-[#F59E0B]/15", text: "text-[#F59E0B]" },
  RUNNING: { bg: "bg-[#3B82F6]/15", text: "text-[#3B82F6]" },
  FINISHED: { bg: "bg-[#10B981]/15", text: "text-[#10B981]" },
  FAILED: { bg: "bg-[#EF4444]/15", text: "text-[#EF4444]" },
};

interface StatusBadgeProps {
  status: Stage | ApprovalStatus | string;
  size?: "sm" | "md";
}

export default function StatusBadge({ status, size = "sm" }: StatusBadgeProps) {
  const colors = stageColors[status] ?? { bg: "bg-[#64748B]/15", text: "text-[#64748B]" };
  return (
    <span
      className={cn(
        "inline-flex items-center rounded-full font-medium",
        colors.bg,
        colors.text,
        size === "sm" ? "px-2.5 py-0.5 text-xs" : "px-3 py-1 text-sm",
      )}
    >
      {status}
    </span>
  );
}
