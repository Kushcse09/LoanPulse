import { useState } from "react";
import { StatusBadge } from "@/components/ui/StatusBadge";
import { Button } from "@/components/ui/button";
import { Input } from "@/components/ui/input";
import {
  Select,
  SelectContent,
  SelectItem,
  SelectTrigger,
  SelectValue,
} from "@/components/ui/select";
import {
  Dialog,
  DialogContent,
  DialogHeader,
  DialogTitle,
  DialogTrigger,
} from "@/components/ui/dialog";
import { Label } from "@/components/ui/label";
import {
  Search,
  Filter,
  Plus,
  Upload,
  CheckCircle,
  XCircle,
  Edit,
  Download,
} from "lucide-react";

const obligations = [
  {
    id: 1,
    type: "Principal Payment",
    borrower: "Tata Motors Limited",
    loanId: "L-2026-001",
    dueDate: "Jan 15, 2026",
    amount: "₹20,00,00,000",
    status: "pending" as const,
    risk: "low" as const,
  },
  {
    id: 2,
    type: "Interest Payment",
    borrower: "Infosys Technologies Ltd",
    loanId: "L-2026-002",
    dueDate: "Jan 18, 2026",
    amount: "₹1,16,00,000",
    status: "pending" as const,
    risk: "medium" as const,
  },
  {
    id: 3,
    type: "Financial Statement",
    borrower: "Mahindra & Mahindra Ltd",
    loanId: "L-2026-003",
    dueDate: "Jan 10, 2026",
    amount: "-",
    status: "overdue" as const,
    risk: "high" as const,
  },
  {
    id: 4,
    type: "Compliance Certificate",
    borrower: "DLF Limited",
    loanId: "L-2026-004",
    dueDate: "Jan 20, 2026",
    amount: "-",
    status: "pending" as const,
    risk: "low" as const,
  },
  {
    id: 5,
    type: "Insurance Renewal",
    borrower: "Adani Ports & SEZ",
    loanId: "L-2026-005",
    dueDate: "Jan 22, 2026",
    amount: "-",
    status: "pending" as const,
    risk: "medium" as const,
  },
  {
    id: 6,
    type: "Principal Payment",
    borrower: "Reliance Industries Ltd",
    loanId: "L-2026-006",
    dueDate: "Jan 31, 2026",
    amount: "₹40,00,00,000",
    status: "pending" as const,
    risk: "low" as const,
  },
  {
    id: 7,
    type: "Covenant Certificate",
    borrower: "Apollo Hospitals Enterprise",
    loanId: "L-2026-007",
    dueDate: "Jan 8, 2026",
    amount: "-",
    status: "compliant" as const,
    risk: "low" as const,
  },
  {
    id: 8,
    type: "Interest Payment",
    borrower: "Tata Motors Limited",
    loanId: "L-2026-001",
    dueDate: "Jan 5, 2026",
    amount: "₹1,00,00,000",
    status: "compliant" as const,
    risk: "low" as const,
  },
];

export default function Obligations() {
  const [searchQuery, setSearchQuery] = useState("");
  const [statusFilter, setStatusFilter] = useState("all");
  const [typeFilter, setTypeFilter] = useState("all");

  const filteredObligations = obligations.filter((ob) => {
    const matchesSearch =
      ob.borrower.toLowerCase().includes(searchQuery.toLowerCase()) ||
      ob.type.toLowerCase().includes(searchQuery.toLowerCase());
    const matchesStatus = statusFilter === "all" || ob.status === statusFilter;
    const matchesType = typeFilter === "all" || ob.type === typeFilter;
    return matchesSearch && matchesStatus && matchesType;
  });

  const stats = {
    total: obligations.length,
    pending: obligations.filter((o) => o.status === "pending").length,
    overdue: obligations.filter((o) => o.status === "overdue").length,
    compliant: obligations.filter((o) => o.status === "compliant").length,
  };

  return (
    <div className="space-y-6 animate-fade-in">
      {/* Page Header */}
      <div className="page-header">
        <div>
          <h1 className="page-title">Obligations</h1>
          <p className="page-subtitle">Track and manage loan obligations and compliance</p>
        </div>
        <div className="flex gap-3">
          <Button variant="outline" size="sm">
            <Download className="h-4 w-4 mr-2" />
            Export
          </Button>
          <Dialog>
            <DialogTrigger asChild>
              <Button size="sm">
                <Plus className="h-4 w-4 mr-2" />
                Add Obligation
              </Button>
            </DialogTrigger>
            <DialogContent>
              <DialogHeader>
                <DialogTitle>Add New Obligation</DialogTitle>
              </DialogHeader>
              <form className="space-y-4 pt-4">
                <div className="space-y-2">
                  <Label>Loan</Label>
                  <Select>
                    <SelectTrigger>
                      <SelectValue placeholder="Select loan" />
                    </SelectTrigger>
                    <SelectContent>
                      <SelectItem value="L-2026-001">L-2026-001 - Tata Motors Limited</SelectItem>
                      <SelectItem value="L-2026-002">L-2026-002 - Infosys Technologies</SelectItem>
                    </SelectContent>
                  </Select>
                </div>
                <div className="space-y-2">
                  <Label>Type</Label>
                  <Select>
                    <SelectTrigger>
                      <SelectValue placeholder="Select type" />
                    </SelectTrigger>
                    <SelectContent>
                      <SelectItem value="principal">Principal Payment</SelectItem>
                      <SelectItem value="interest">Interest Payment</SelectItem>
                      <SelectItem value="financial">Financial Statement</SelectItem>
                      <SelectItem value="compliance">Compliance Certificate</SelectItem>
                    </SelectContent>
                  </Select>
                </div>
                <div className="space-y-2">
                  <Label>Due Date</Label>
                  <Input type="date" />
                </div>
                <div className="space-y-2">
                  <Label>Amount (if applicable)</Label>
                  <Input placeholder="$0.00" />
                </div>
                <div className="flex justify-end gap-3 pt-4">
                  <Button variant="outline">Cancel</Button>
                  <Button>Create Obligation</Button>
                </div>
              </form>
            </DialogContent>
          </Dialog>
        </div>
      </div>

      {/* Stats */}
      <div className="grid grid-cols-4 gap-4">
        <div className="bg-card rounded-lg border p-4">
          <p className="text-sm text-muted-foreground">Total</p>
          <p className="text-2xl font-semibold mt-1">{stats.total}</p>
        </div>
        <div className="bg-card rounded-lg border p-4">
          <p className="text-sm text-muted-foreground">Pending</p>
          <p className="text-2xl font-semibold mt-1 text-amber-600">{stats.pending}</p>
        </div>
        <div className="bg-card rounded-lg border p-4">
          <p className="text-sm text-muted-foreground">Overdue</p>
          <p className="text-2xl font-semibold mt-1 text-red-600">{stats.overdue}</p>
        </div>
        <div className="bg-card rounded-lg border p-4">
          <p className="text-sm text-muted-foreground">Compliant</p>
          <p className="text-2xl font-semibold mt-1 text-green-600">{stats.compliant}</p>
        </div>
      </div>

      {/* Filters */}
      <div className="flex flex-col sm:flex-row gap-4">
        <div className="relative flex-1 max-w-md">
          <Search className="absolute left-3 top-1/2 -translate-y-1/2 h-4 w-4 text-muted-foreground" />
          <Input
            placeholder="Search obligations..."
            value={searchQuery}
            onChange={(e) => setSearchQuery(e.target.value)}
            className="pl-9"
          />
        </div>
        <div className="flex gap-3">
          <Select value={statusFilter} onValueChange={setStatusFilter}>
            <SelectTrigger className="w-[140px]">
              <Filter className="h-4 w-4 mr-2" />
              <SelectValue placeholder="Status" />
            </SelectTrigger>
            <SelectContent>
              <SelectItem value="all">All Status</SelectItem>
              <SelectItem value="pending">Pending</SelectItem>
              <SelectItem value="overdue">Overdue</SelectItem>
              <SelectItem value="compliant">Compliant</SelectItem>
            </SelectContent>
          </Select>
          <Select value={typeFilter} onValueChange={setTypeFilter}>
            <SelectTrigger className="w-[180px]">
              <SelectValue placeholder="All Types" />
            </SelectTrigger>
            <SelectContent>
              <SelectItem value="all">All Types</SelectItem>
              <SelectItem value="Principal Payment">Principal Payment</SelectItem>
              <SelectItem value="Interest Payment">Interest Payment</SelectItem>
              <SelectItem value="Financial Statement">Financial Statement</SelectItem>
              <SelectItem value="Compliance Certificate">Compliance Certificate</SelectItem>
            </SelectContent>
          </Select>
        </div>
      </div>

      {/* Obligations Table */}
      <div className="bg-card rounded-lg border overflow-hidden">
        <div className="overflow-x-auto">
          <table className="data-table">
            <thead>
              <tr>
                <th>Type</th>
                <th>Borrower</th>
                <th>Loan ID</th>
                <th>Due Date</th>
                <th className="text-right">Amount</th>
                <th>Status</th>
                <th>Risk</th>
                <th>Actions</th>
              </tr>
            </thead>
            <tbody>
              {filteredObligations.map((ob) => (
                <tr key={ob.id}>
                  <td className="font-medium">{ob.type}</td>
                  <td>{ob.borrower}</td>
                  <td className="text-primary">{ob.loanId}</td>
                  <td>{ob.dueDate}</td>
                  <td className="text-right font-medium">{ob.amount}</td>
                  <td>
                    <StatusBadge status={ob.status} />
                  </td>
                  <td>
                    <StatusBadge status={ob.risk} />
                  </td>
                  <td>
                    <div className="flex gap-1">
                      {ob.status === "pending" && (
                        <>
                          <Button
                            variant="ghost"
                            size="sm"
                            className="h-8 w-8 p-0 text-green-600 hover:text-green-700 hover:bg-green-50"
                            title="Mark Compliant"
                          >
                            <CheckCircle className="h-4 w-4" />
                          </Button>
                          <Button
                            variant="ghost"
                            size="sm"
                            className="h-8 w-8 p-0 text-red-600 hover:text-red-700 hover:bg-red-50"
                            title="Mark Breached"
                          >
                            <XCircle className="h-4 w-4" />
                          </Button>
                        </>
                      )}
                      <Button
                        variant="ghost"
                        size="sm"
                        className="h-8 w-8 p-0"
                        title="Upload Evidence"
                      >
                        <Upload className="h-4 w-4" />
                      </Button>
                      <Button
                        variant="ghost"
                        size="sm"
                        className="h-8 w-8 p-0"
                        title="Edit"
                      >
                        <Edit className="h-4 w-4" />
                      </Button>
                    </div>
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>

        {/* Pagination */}
        <div className="flex items-center justify-between px-4 py-3 border-t bg-muted/30">
          <p className="text-sm text-muted-foreground">
            Showing {filteredObligations.length} of {obligations.length} obligations
          </p>
          <div className="flex gap-2">
            <Button variant="outline" size="sm" disabled>
              Previous
            </Button>
            <Button variant="outline" size="sm">
              Next
            </Button>
          </div>
        </div>
      </div>
    </div>
  );
}
