import { NavLink } from "react-router-dom";
import { Activity, LayoutDashboard, FlaskConical, Box, GitCompareArrows, ShieldCheck, Settings, ChevronLeft, ChevronRight } from "lucide-react";
import { useState } from "react";
import { cn } from "@/utils/cn";

const navItems = [
  { to: "/", icon: LayoutDashboard, label: "Dashboard" },
  { to: "/experiments", icon: FlaskConical, label: "Experiments" },
  { to: "/models", icon: Box, label: "Models" },
  { to: "/comparison", icon: GitCompareArrows, label: "Comparison" },
  { to: "/approvals", icon: ShieldCheck, label: "Approvals", badge: 3 },
  { to: "/settings", icon: Settings, label: "Settings" },
];

export default function Sidebar() {
  const [collapsed, setCollapsed] = useState(false);

  return (
    <aside
      className={cn(
        "fixed left-0 top-0 h-screen bg-[#0D0D14] border-r border-[#1E293B] flex flex-col z-50 transition-all duration-300",
        collapsed ? "w-[68px]" : "w-[260px]",
      )}
    >
      {/* Logo */}
      <div className="flex items-center gap-3 px-5 h-16 border-b border-[#1E293B]">
        <Activity className="w-6 h-6 text-[#6366F1] shrink-0" />
        {!collapsed && <span className="text-lg font-bold tracking-tight">MLFlow Hub</span>}
      </div>

      {/* Nav */}
      <nav className="flex-1 py-4 flex flex-col gap-1 px-3">
        {navItems.map((item) => (
          <NavLink
            key={item.to}
            to={item.to}
            end={item.to === "/"}
            className={({ isActive }) =>
              cn(
                "flex items-center gap-3 px-3 py-2.5 rounded-lg text-sm font-medium transition-colors relative",
                isActive
                  ? "bg-[#6366F1]/15 text-[#6366F1] border-l-2 border-[#6366F1]"
                  : "text-[#94A3B8] hover:bg-[#1E293B]/50 hover:text-[#F8FAFC]",
              )
            }
          >
            <item.icon className="w-5 h-5 shrink-0" />
            {!collapsed && (
              <>
                <span>{item.label}</span>
                {item.badge && (
                  <span className="ml-auto bg-[#EF4444] text-white text-[10px] font-bold rounded-full w-5 h-5 flex items-center justify-center">
                    {item.badge}
                  </span>
                )}
              </>
            )}
          </NavLink>
        ))}
      </nav>

      {/* User section */}
      <div className="border-t border-[#1E293B] px-4 py-3 flex items-center gap-3">
        <div className="w-8 h-8 rounded-full bg-[#6366F1] flex items-center justify-center text-xs font-bold shrink-0">
          SC
        </div>
        {!collapsed && (
          <div className="flex-1 min-w-0">
            <p className="text-sm font-medium truncate">Sarah Chen</p>
            <p className="text-xs text-[#64748B] truncate">ML Engineer</p>
          </div>
        )}
      </div>

      {/* Collapse toggle */}
      <button
        onClick={() => setCollapsed(!collapsed)}
        className="absolute -right-3 top-20 w-6 h-6 bg-[#1E293B] border border-[#334155] rounded-full flex items-center justify-center hover:bg-[#334155] transition-colors"
      >
        {collapsed ? <ChevronRight className="w-3 h-3" /> : <ChevronLeft className="w-3 h-3" />}
      </button>
    </aside>
  );
}
