import { useState } from "react";
import { useParams, Link } from "react-router-dom";
import { StatusBadge } from "@/components/ui/StatusBadge";
import { Button } from "@/components/ui/button";
import { Tabs, TabsContent, TabsList, TabsTrigger } from "@/components/ui/tabs";
import {
  ArrowLeft,
  Building2,
  Calendar,
  DollarSign,
  FileText,
  Shield,
  AlertTriangle,
  Leaf,
  History,
  Upload,
  Plus,
  Download,
  Eye,
} from "lucide-react";

// Mock loan data
const loanData = {
  id: "L-2026-001",
  borrower: "Tata Motors Limited",
  facility: "Revolving Credit Facility",
  principal: "₹400,00,00,000",
  outstanding: "₹280,00,00,000",
  availableCredit: "₹120,00,00,000",
  interestRate: "MCLR + 2.50%",
  maturity: "December 15, 2026",
  status: "active" as const,
  risk: "low" as const,
  agent: "State Bank of India",
  industry: "Automobile Manufacturing",
  purpose: "Working Capital & General Corporate Purposes",
};

const documents = [
  { id: 1, name: "Credit Agreement", date: "Jan 15, 2025", type: "Legal" },
  { id: 2, name: "Security Agreement", date: "Jan 15, 2025", type: "Legal" },
  { id: 3, name: "Q3 2025 Financials", date: "Oct 30, 2025", type: "Financial" },
  { id: 4, name: "Insurance Certificate", date: "Nov 1, 2025", type: "Compliance" },
  { id: 5, name: "Compliance Certificate", date: "Jan 10, 2026", type: "Compliance" },
];

const obligations = [
  { id: 1, type: "Principal Payment", dueDate: "Jan 15, 2026", amount: "₹20,00,00,000", status: "pending" as const },
  { id: 2, type: "Interest Payment", dueDate: "Jan 15, 2026", amount: "₹1,16,00,000", status: "pending" as const },
  { id: 3, type: "Financial Statement", dueDate: "Jan 31, 2026", amount: "-", status: "pending" as const },
  { id: 4, type: "Compliance Certificate", dueDate: "Jan 10, 2026", amount: "-", status: "compliant" as const },
];

const covenants = [
  { id: 1, name: "Maximum Debt/EBITDA", required: "≤ 3.50x", actual: "2.85x", status: "compliant" as const },
  { id: 2, name: "Minimum Interest Coverage", required: "≥ 3.00x", actual: "4.25x", status: "compliant" as const },
  { id: 3, name: "Minimum Liquidity", required: "≥ $10M", actual: "$18.5M", status: "compliant" as const },
  { id: 4, name: "Maximum CapEx", required: "≤ $25M/yr", actual: "$22M", status: "compliant" as const },
];

const esgMetrics = [
  { category: "Environmental", score: "B+", trend: "stable" },
  { category: "Social", score: "A-", trend: "improving" },
  { category: "Governance", score: "A", trend: "stable" },
];

const alerts = [
  { id: 1, title: "Principal payment due in 5 days", severity: "medium" as const, date: "Jan 10, 2026" },
  { id: 2, title: "Insurance renewal required", severity: "low" as const, date: "Jan 5, 2026" },
];

const auditTrail = [
  { id: 1, action: "Compliance certificate uploaded", user: "Priya Sharma", date: "Jan 10, 2026 2:30 PM" },
  { id: 2, action: "Covenant calculation updated", user: "Rajesh Kumar", date: "Jan 8, 2026 11:15 AM" },
  { id: 3, action: "Interest payment processed", user: "System", date: "Dec 15, 2025 9:00 AM" },
  { id: 4, action: "Loan drawn - ₹4,00,00,000", user: "Priya Sharma", date: "Dec 1, 2025 10:30 AM" },
];

export default function LoanDetails() {
  const { loanId } = useParams();
  const [activeTab, setActiveTab] = useState("overview");

  return (
    <div className="space-y-6 animate-fade-in">
      {/* Breadcrumb & Header */}
      <div>
        <Link
          to="/loans"
          className="inline-flex items-center text-sm text-muted-foreground hover:text-foreground mb-4"
        >
          <ArrowLeft className="h-4 w-4 mr-1" />
          Back to Loans
        </Link>

        <div className="flex items-start justify-between">
          <div>
            <div className="flex items-center gap-3">
              <h1 className="page-title">{loanData.borrower}</h1>
              <StatusBadge status={loanData.status} />
              <StatusBadge status={loanData.risk} />
            </div>
            <p className="page-subtitle mt-1">
              {loanData.id} • {loanData.facility}
            </p>
          </div>
          <div className="flex gap-3">
            <Button variant="outline" size="sm">
              <Download className="h-4 w-4 mr-2" />
              Export
            </Button>
            <Button size="sm">Edit Loan</Button>
          </div>
        </div>
      </div>

      {/* Quick Stats */}
      <div className="grid grid-cols-2 lg:grid-cols-4 gap-4">
        <div className="bg-card rounded-lg border p-4">
          <div className="flex items-center gap-2 text-muted-foreground mb-1">
            <DollarSign className="h-4 w-4" />
            <span className="text-xs uppercase tracking-wide">Principal</span>
          </div>
          <p className="text-xl font-semibold">{loanData.principal}</p>
        </div>
        <div className="bg-card rounded-lg border p-4">
          <div className="flex items-center gap-2 text-muted-foreground mb-1">
            <DollarSign className="h-4 w-4" />
            <span className="text-xs uppercase tracking-wide">Outstanding</span>
          </div>
          <p className="text-xl font-semibold">{loanData.outstanding}</p>
        </div>
        <div className="bg-card rounded-lg border p-4">
          <div className="flex items-center gap-2 text-muted-foreground mb-1">
            <Calendar className="h-4 w-4" />
            <span className="text-xs uppercase tracking-wide">Maturity</span>
          </div>
          <p className="text-xl font-semibold">{loanData.maturity}</p>
        </div>
        <div className="bg-card rounded-lg border p-4">
          <div className="flex items-center gap-2 text-muted-foreground mb-1">
            <Building2 className="h-4 w-4" />
            <span className="text-xs uppercase tracking-wide">Agent</span>
          </div>
          <p className="text-xl font-semibold truncate">{loanData.agent}</p>
        </div>
      </div>

      {/* Tabs */}
      <Tabs value={activeTab} onValueChange={setActiveTab} className="space-y-4">
        <TabsList className="bg-muted/50 p-1 h-auto flex-wrap">
          <TabsTrigger value="overview" className="gap-2">
            <FileText className="h-4 w-4" />
            Overview
          </TabsTrigger>
          <TabsTrigger value="documents" className="gap-2">
            <FileText className="h-4 w-4" />
            Documents
          </TabsTrigger>
          <TabsTrigger value="obligations" className="gap-2">
            <Calendar className="h-4 w-4" />
            Obligations
          </TabsTrigger>
          <TabsTrigger value="covenants" className="gap-2">
            <Shield className="h-4 w-4" />
            Covenants
          </TabsTrigger>
          <TabsTrigger value="esg" className="gap-2">
            <Leaf className="h-4 w-4" />
            ESG
          </TabsTrigger>
          <TabsTrigger value="alerts" className="gap-2">
            <AlertTriangle className="h-4 w-4" />
            Alerts
          </TabsTrigger>
          <TabsTrigger value="audit" className="gap-2">
            <History className="h-4 w-4" />
            Audit Trail
          </TabsTrigger>
        </TabsList>

        {/* Overview Tab */}
        <TabsContent value="overview" className="space-y-6">
          <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
            <div className="bg-card rounded-lg border p-5 space-y-4">
              <h3 className="font-medium">Loan Details</h3>
              <dl className="space-y-3">
                <div className="flex justify-between">
                  <dt className="text-muted-foreground">Facility Type</dt>
                  <dd className="font-medium">{loanData.facility}</dd>
                </div>
                <div className="flex justify-between">
                  <dt className="text-muted-foreground">Interest Rate</dt>
                  <dd className="font-medium">{loanData.interestRate}</dd>
                </div>
                <div className="flex justify-between">
                  <dt className="text-muted-foreground">Available Credit</dt>
                  <dd className="font-medium text-success">{loanData.availableCredit}</dd>
                </div>
                <div className="flex justify-between">
                  <dt className="text-muted-foreground">Industry</dt>
                  <dd className="font-medium">{loanData.industry}</dd>
                </div>
                <div className="flex justify-between">
                  <dt className="text-muted-foreground">Purpose</dt>
                  <dd className="font-medium text-right max-w-[200px]">{loanData.purpose}</dd>
                </div>
              </dl>
            </div>

            <div className="bg-card rounded-lg border p-5 space-y-4">
              <h3 className="font-medium">Covenant Summary</h3>
              <div className="space-y-3">
                {covenants.slice(0, 3).map((covenant) => (
                  <div key={covenant.id} className="flex items-center justify-between">
                    <span className="text-muted-foreground">{covenant.name}</span>
                    <div className="flex items-center gap-2">
                      <span className="font-medium">{covenant.actual}</span>
                      <StatusBadge status={covenant.status} />
                    </div>
                  </div>
                ))}
              </div>
            </div>
          </div>
        </TabsContent>

        {/* Documents Tab */}
        <TabsContent value="documents">
          <div className="bg-card rounded-lg border">
            <div className="flex items-center justify-between p-5 border-b">
              <h3 className="font-medium">Documents</h3>
              <Button size="sm">
                <Upload className="h-4 w-4 mr-2" />
                Upload Document
              </Button>
            </div>
            <table className="data-table">
              <thead>
                <tr>
                  <th>Document Name</th>
                  <th>Type</th>
                  <th>Date</th>
                  <th>Actions</th>
                </tr>
              </thead>
              <tbody>
                {documents.map((doc) => (
                  <tr key={doc.id}>
                    <td className="font-medium">{doc.name}</td>
                    <td>{doc.type}</td>
                    <td>{doc.date}</td>
                    <td>
                      <div className="flex gap-2">
                        <Button variant="ghost" size="sm">
                          <Eye className="h-4 w-4" />
                        </Button>
                        <Button variant="ghost" size="sm">
                          <Download className="h-4 w-4" />
                        </Button>
                      </div>
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </TabsContent>

        {/* Obligations Tab */}
        <TabsContent value="obligations">
          <div className="bg-card rounded-lg border">
            <div className="flex items-center justify-between p-5 border-b">
              <h3 className="font-medium">Obligations</h3>
              <Button size="sm">
                <Plus className="h-4 w-4 mr-2" />
                Add Obligation
              </Button>
            </div>
            <table className="data-table">
              <thead>
                <tr>
                  <th>Type</th>
                  <th>Due Date</th>
                  <th>Amount</th>
                  <th>Status</th>
                  <th>Actions</th>
                </tr>
              </thead>
              <tbody>
                {obligations.map((ob) => (
                  <tr key={ob.id}>
                    <td className="font-medium">{ob.type}</td>
                    <td>{ob.dueDate}</td>
                    <td>{ob.amount}</td>
                    <td>
                      <StatusBadge status={ob.status} />
                    </td>
                    <td>
                      <Button variant="outline" size="sm">
                        Mark Complete
                      </Button>
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </TabsContent>

        {/* Covenants Tab */}
        <TabsContent value="covenants">
          <div className="bg-card rounded-lg border">
            <div className="p-5 border-b">
              <h3 className="font-medium">Financial Covenants</h3>
            </div>
            <table className="data-table">
              <thead>
                <tr>
                  <th>Covenant</th>
                  <th>Required</th>
                  <th>Actual</th>
                  <th>Status</th>
                </tr>
              </thead>
              <tbody>
                {covenants.map((cov) => (
                  <tr key={cov.id}>
                    <td className="font-medium">{cov.name}</td>
                    <td className="text-muted-foreground">{cov.required}</td>
                    <td className="font-medium">{cov.actual}</td>
                    <td>
                      <StatusBadge status={cov.status} />
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </TabsContent>

        {/* ESG Tab */}
        <TabsContent value="esg">
          <div className="bg-card rounded-lg border p-5">
            <h3 className="font-medium mb-4">ESG Ratings</h3>
            <div className="grid grid-cols-3 gap-6">
              {esgMetrics.map((metric) => (
                <div key={metric.category} className="text-center p-4 rounded-lg bg-muted/30">
                  <p className="text-sm text-muted-foreground">{metric.category}</p>
                  <p className="text-3xl font-semibold mt-2">{metric.score}</p>
                  <p className="text-xs text-muted-foreground mt-1 capitalize">{metric.trend}</p>
                </div>
              ))}
            </div>
          </div>
        </TabsContent>

        {/* Alerts Tab */}
        <TabsContent value="alerts">
          <div className="bg-card rounded-lg border">
            <div className="p-5 border-b">
              <h3 className="font-medium">Active Alerts</h3>
            </div>
            <div className="divide-y">
              {alerts.map((alert) => (
                <div key={alert.id} className="p-4 flex items-center justify-between">
                  <div>
                    <p className="font-medium">{alert.title}</p>
                    <p className="text-sm text-muted-foreground">{alert.date}</p>
                  </div>
                  <StatusBadge status={alert.severity} />
                </div>
              ))}
            </div>
          </div>
        </TabsContent>

        {/* Audit Trail Tab */}
        <TabsContent value="audit">
          <div className="bg-card rounded-lg border">
            <div className="p-5 border-b">
              <h3 className="font-medium">Audit Trail</h3>
            </div>
            <div className="divide-y">
              {auditTrail.map((entry) => (
                <div key={entry.id} className="p-4">
                  <p className="font-medium">{entry.action}</p>
                  <p className="text-sm text-muted-foreground mt-1">
                    {entry.user} • {entry.date}
                  </p>
                </div>
              ))}
            </div>
          </div>
        </TabsContent>
      </Tabs>
    </div>
  );
}
