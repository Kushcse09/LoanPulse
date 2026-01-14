import { cn } from "@/lib/utils";

type StatusType = 
  | "active" 
  | "pending" 
  | "overdue" 
  | "compliant" 
  | "breached" 
  | "draft"
  | "closed"
  | "low"
  | "medium"
  | "high";

interface StatusBadgeProps {
  status: StatusType;
  className?: string;
}

const statusConfig: Record<StatusType, { label: string; className: string }> = {
  active: {
    label: "Active",
    className: "bg-green-100 text-green-800",
  },
  pending: {
    label: "Pending",
    className: "bg-amber-100 text-amber-800",
  },
  overdue: {
    label: "Overdue",
    className: "bg-red-100 text-red-800",
  },
  compliant: {
    label: "Compliant",
    className: "bg-green-100 text-green-800",
  },
  breached: {
    label: "Breached",
    className: "bg-red-100 text-red-800",
  },
  draft: {
    label: "Draft",
    className: "bg-slate-100 text-slate-700",
  },
  closed: {
    label: "Closed",
    className: "bg-slate-100 text-slate-600",
  },
  low: {
    label: "Low",
    className: "bg-green-100 text-green-800",
  },
  medium: {
    label: "Medium",
    className: "bg-amber-100 text-amber-800",
  },
  high: {
    label: "High",
    className: "bg-red-100 text-red-800",
  },
};

export function StatusBadge({ status, className }: StatusBadgeProps) {
  const config = statusConfig[status];
  
  return (
    <span
      className={cn(
        "inline-flex items-center px-2 py-0.5 rounded text-xs font-medium",
        config.className,
        className
      )}
    >
      {config.label}
    </span>
  );
}
