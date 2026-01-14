import { StatusBadge } from "@/components/ui/StatusBadge";
import { Button } from "@/components/ui/button";
import { Shield, AlertTriangle, CheckCircle, Clock, ArrowRight } from "lucide-react";
import { Link } from "react-router-dom";

const alerts = [
  {
    id: 1,
    title: "Debt/EBITDA Covenant Breach",
    borrower: "Mahindra & Mahindra Ltd",
    loanId: "L-2026-003",
    severity: "high" as const,
    date: "Jan 10, 2026",
    description: "Current ratio of 3.85x exceeds maximum allowed 3.50x",
  },
  {
    id: 2,
    title: "Financial Statement Overdue",
    borrower: "Mahindra & Mahindra Ltd",
    loanId: "L-2026-003",
    severity: "high" as const,
    date: "Jan 10, 2026",
    description: "Q3 2025 financials were due on Jan 10, 2026",
  },
  {
    id: 3,
    title: "Insurance Certificate Expiring",
    borrower: "Adani Ports & SEZ",
    loanId: "L-2026-005",
    severity: "medium" as const,
    date: "Jan 8, 2026",
    description: "Current insurance certificate expires on Jan 22, 2026",
  },
  {
    id: 4,
    title: "Principal Payment Due Soon",
    borrower: "Tata Motors Limited",
    loanId: "L-2026-001",
    severity: "low" as const,
    date: "Jan 10, 2026",
    description: "₹20 Cr principal payment due on Jan 15, 2026",
  },
];

const complianceChecklist = [
  { id: 1, item: "All Q3 financial statements received", status: "pending", due: "12 loans pending" },
  { id: 2, item: "Covenant calculations updated", status: "complete", due: "247 loans complete" },
  { id: 3, item: "Insurance certificates current", status: "warning", due: "3 expiring soon" },
  { id: 4, item: "Compliance certificates filed", status: "complete", due: "All current" },
  { id: 5, item: "Borrowing base certificates", status: "pending", due: "5 loans pending" },
];

export default function Compliance() {
  return (
    <div className="space-y-6 animate-fade-in">
      {/* Page Header */}
      <div className="page-header">
        <div>
          <h1 className="page-title">Compliance</h1>
          <p className="page-subtitle">Monitor compliance status and manage alerts</p>
        </div>
      </div>

      {/* Summary Cards */}
      <div className="grid grid-cols-1 md:grid-cols-4 gap-4">
        <div className="bg-card rounded-lg border p-5">
          <div className="flex items-center gap-3">
            <div className="p-2 rounded-lg bg-green-100">
              <CheckCircle className="h-5 w-5 text-green-600" />
            </div>
            <div>
              <p className="text-2xl font-semibold">189</p>
              <p className="text-sm text-muted-foreground">Fully Compliant</p>
            </div>
          </div>
        </div>
        <div className="bg-card rounded-lg border p-5">
          <div className="flex items-center gap-3">
            <div className="p-2 rounded-lg bg-amber-100">
              <Clock className="h-5 w-5 text-amber-600" />
            </div>
            <div>
              <p className="text-2xl font-semibold">54</p>
              <p className="text-sm text-muted-foreground">Under Review</p>
            </div>
          </div>
        </div>
        <div className="bg-card rounded-lg border p-5">
          <div className="flex items-center gap-3">
            <div className="p-2 rounded-lg bg-red-100">
              <AlertTriangle className="h-5 w-5 text-red-600" />
            </div>
            <div>
              <p className="text-2xl font-semibold">4</p>
              <p className="text-sm text-muted-foreground">Non-Compliant</p>
            </div>
          </div>
        </div>
        <div className="bg-card rounded-lg border p-5">
          <div className="flex items-center gap-3">
            <div className="p-2 rounded-lg bg-primary/10">
              <Shield className="h-5 w-5 text-primary" />
            </div>
            <div>
              <p className="text-2xl font-semibold">76.5%</p>
              <p className="text-sm text-muted-foreground">Compliance Rate</p>
            </div>
          </div>
        </div>
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
        {/* Active Alerts */}
        <div className="lg:col-span-2 bg-card rounded-lg border">
          <div className="flex items-center justify-between p-5 border-b">
            <h3 className="font-medium">Active Compliance Alerts</h3>
            <span className="text-sm text-muted-foreground">
              {alerts.length} alerts
            </span>
          </div>
          <div className="divide-y">
            {alerts.map((alert) => (
              <div key={alert.id} className="p-4 hover:bg-muted/30 transition-colors">
                <div className="flex items-start justify-between gap-4">
                  <div className="flex-1">
                    <div className="flex items-center gap-2 mb-1">
                      <StatusBadge status={alert.severity} />
                      <span className="text-xs text-muted-foreground">{alert.date}</span>
                    </div>
                    <p className="font-medium">{alert.title}</p>
                    <p className="text-sm text-muted-foreground mt-0.5">
                      {alert.borrower} ({alert.loanId})
                    </p>
                    <p className="text-sm text-muted-foreground mt-1">
                      {alert.description}
                    </p>
                  </div>
                  <Link
                    to={`/loans/${alert.loanId}`}
                    className="inline-flex items-center text-sm text-primary hover:underline shrink-0"
                  >
                    View <ArrowRight className="h-4 w-4 ml-1" />
                  </Link>
                </div>
              </div>
            ))}
          </div>
        </div>

        {/* Compliance Checklist */}
        <div className="bg-card rounded-lg border">
          <div className="p-5 border-b">
            <h3 className="font-medium">Monthly Checklist</h3>
            <p className="text-sm text-muted-foreground mt-1">January 2026</p>
          </div>
          <div className="divide-y">
            {complianceChecklist.map((item) => (
              <div key={item.id} className="p-4 flex items-start gap-3">
                <div className="mt-0.5">
                  {item.status === "complete" ? (
                    <CheckCircle className="h-5 w-5 text-green-600" />
                  ) : item.status === "warning" ? (
                    <AlertTriangle className="h-5 w-5 text-amber-600" />
                  ) : (
                    <Clock className="h-5 w-5 text-muted-foreground" />
                  )}
                </div>
                <div>
                  <p className="text-sm font-medium">{item.item}</p>
                  <p className="text-xs text-muted-foreground mt-0.5">{item.due}</p>
                </div>
              </div>
            ))}
          </div>
          <div className="p-4 border-t">
            <Button variant="outline" className="w-full" size="sm">
              View Full Checklist
            </Button>
          </div>
        </div>
      </div>
    </div>
  );
}
