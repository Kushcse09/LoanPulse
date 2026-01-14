import { MetricCard } from "@/components/ui/MetricCard";
import { StatusBadge } from "@/components/ui/StatusBadge";
import {
  FileText,
  ClipboardCheck,
  AlertTriangle,
  TrendingUp,
  ArrowRight,
  Clock,
} from "lucide-react";
import { Button } from "@/components/ui/button";
import { Link } from "react-router-dom";

const recentAlerts = [
  {
    id: 1,
    title: "Covenant Breach - Debt/EBITDA Ratio",
    loan: "Tata Motors Facility A",
    time: "2 hours ago",
    severity: "high" as const,
  },
  {
    id: 2,
    title: "Financial Statement Due",
    loan: "Infosys Technologies Series B",
    time: "5 hours ago",
    severity: "medium" as const,
  },
  {
    id: 3,
    title: "Interest Payment Overdue",
    loan: "Mahindra Manufacturing",
    time: "1 day ago",
    severity: "high" as const,
  },
  {
    id: 4,
    title: "Insurance Certificate Expiring",
    loan: "DLF Real Estate",
    time: "2 days ago",
    severity: "low" as const,
  },
];

const upcomingObligations = [
  {
    id: 1,
    type: "Principal Payment",
    borrower: "Tata Motors Ltd",
    dueDate: "Jan 15, 2026",
    amount: "₹20,00,00,000",
    status: "pending" as const,
  },
  {
    id: 2,
    type: "Financial Statement",
    borrower: "Infosys Technologies",
    dueDate: "Jan 18, 2026",
    amount: "-",
    status: "pending" as const,
  },
  {
    id: 3,
    type: "Compliance Certificate",
    borrower: "Mahindra & Mahindra",
    dueDate: "Jan 20, 2026",
    amount: "-",
    status: "overdue" as const,
  },
  {
    id: 4,
    type: "Interest Payment",
    borrower: "DLF Limited",
    dueDate: "Jan 22, 2026",
    amount: "₹1,05,00,000",
    status: "pending" as const,
  },
];

export default function Dashboard() {
  return (
    <div className="space-y-6 animate-fade-in">
      {/* Page Header */}
      <div className="page-header">
        <div>
          <h1 className="page-title">Dashboard</h1>
          <p className="page-subtitle">Overview of your loan portfolio</p>
        </div>
        <div className="flex gap-3">
          <Button variant="outline" size="sm">
            <Clock className="h-4 w-4 mr-2" />
            Last updated: Just now
          </Button>
        </div>
      </div>

      {/* Metrics Grid */}
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4">
        <MetricCard
          title="Active Loans"
          value="247"
          change={{ value: "12 this month", positive: true }}
          icon={FileText}
          iconColor="text-primary"
        />
        <MetricCard
          title="Obligations Due This Week"
          value="18"
          change={{ value: "3 overdue", positive: false }}
          icon={ClipboardCheck}
          iconColor="text-warning"
        />
        <MetricCard
          title="Compliance Risk"
          value="4 High"
          change={{ value: "2 new alerts", positive: false }}
          icon={AlertTriangle}
          iconColor="text-destructive"
        />
        <MetricCard
          title="Portfolio Value"
          value="₹10,000 Cr"
          change={{ value: "+5.2% MTD", positive: true }}
          icon={TrendingUp}
          iconColor="text-success"
        />
      </div>

      {/* Risk Summary */}
      <div className="bg-card rounded-lg border p-5">
        <h3 className="font-medium mb-4">Compliance Risk Summary</h3>
        <div className="grid grid-cols-3 gap-4">
          <div className="flex items-center gap-4 p-4 rounded-lg bg-green-50">
            <div className="w-3 h-3 rounded-full bg-green-500" />
            <div>
              <p className="text-2xl font-semibold text-green-700">189</p>
              <p className="text-sm text-green-600">Low Risk</p>
            </div>
          </div>
          <div className="flex items-center gap-4 p-4 rounded-lg bg-amber-50">
            <div className="w-3 h-3 rounded-full bg-amber-500" />
            <div>
              <p className="text-2xl font-semibold text-amber-700">54</p>
              <p className="text-sm text-amber-600">Medium Risk</p>
            </div>
          </div>
          <div className="flex items-center gap-4 p-4 rounded-lg bg-red-50">
            <div className="w-3 h-3 rounded-full bg-red-500" />
            <div>
              <p className="text-2xl font-semibold text-red-700">4</p>
              <p className="text-sm text-red-600">High Risk</p>
            </div>
          </div>
        </div>
      </div>

      {/* Two Column Layout */}
      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        {/* Recent Alerts */}
        <div className="bg-card rounded-lg border">
          <div className="flex items-center justify-between p-5 border-b">
            <h3 className="font-medium">Recent Alerts</h3>
            <Link
              to="/alerts"
              className="text-sm text-primary hover:underline flex items-center gap-1"
            >
              View all <ArrowRight className="h-3 w-3" />
            </Link>
          </div>
          <div className="divide-y">
            {recentAlerts.map((alert) => (
              <div key={alert.id} className="p-4 hover:bg-muted/30 transition-colors">
                <div className="flex items-start justify-between gap-4">
                  <div className="flex-1 min-w-0">
                    <p className="font-medium text-sm truncate">{alert.title}</p>
                    <p className="text-sm text-muted-foreground mt-0.5">
                      {alert.loan}
                    </p>
                  </div>
                  <StatusBadge status={alert.severity} />
                </div>
                <p className="text-xs text-muted-foreground mt-2">{alert.time}</p>
              </div>
            ))}
          </div>
        </div>

        {/* Upcoming Obligations */}
        <div className="bg-card rounded-lg border">
          <div className="flex items-center justify-between p-5 border-b">
            <h3 className="font-medium">Obligations Due This Week</h3>
            <Link
              to="/obligations"
              className="text-sm text-primary hover:underline flex items-center gap-1"
            >
              View all <ArrowRight className="h-3 w-3" />
            </Link>
          </div>
          <div className="overflow-x-auto">
            <table className="data-table">
              <thead>
                <tr>
                  <th>Type</th>
                  <th>Borrower</th>
                  <th>Due Date</th>
                  <th>Status</th>
                </tr>
              </thead>
              <tbody>
                {upcomingObligations.map((obligation) => (
                  <tr key={obligation.id}>
                    <td className="font-medium">{obligation.type}</td>
                    <td>{obligation.borrower}</td>
                    <td>{obligation.dueDate}</td>
                    <td>
                      <StatusBadge status={obligation.status} />
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </div>
      </div>
    </div>
  );
}
