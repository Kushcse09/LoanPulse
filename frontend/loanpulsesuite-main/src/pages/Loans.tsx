import { useState, useEffect } from "react";
import { Link } from "react-router-dom";
import { Button } from "@/components/ui/button";
import { Input } from "@/components/ui/input";
import { Label } from "@/components/ui/label";
import { StatusBadge } from "@/components/ui/StatusBadge";
import { RiskBadge } from "@/components/ui/RiskBadge";
import {
  Dialog,
  DialogContent,
  DialogHeader,
  DialogTitle,
  DialogTrigger,
} from "@/components/ui/dialog";
import {
  Select,
  SelectContent,
  SelectItem,
  SelectTrigger,
  SelectValue,
} from "@/components/ui/select";
import { Search, Download, Plus, ExternalLink, Loader2 } from "lucide-react";
import { loansApi, Loan, CreateLoanData } from "@/lib/api";
import { useToast } from "@/hooks/use-toast";

// Status mapping for backend enum to frontend display
const statusMap: Record<string, "active" | "pending" | "closed"> = {
  ACTIVE: "active",
  PENDING: "pending",
  CLOSED: "closed",
  DEFAULTED: "closed",
};

// Format currency to INR
const formatINR = (amount: number) => {
  // Convert to crores
  const crores = amount / 10000000;
  if (crores >= 1) {
    return `₹${crores.toFixed(0)} Cr`;
  }
  // Convert to lakhs
  const lakhs = amount / 100000;
  return `₹${lakhs.toFixed(0)} Lakh`;
};

export default function Loans() {
  const [loans, setLoans] = useState<Loan[]>([]);
  const [loading, setLoading] = useState(true);
  const [searchTerm, setSearchTerm] = useState("");
  const [statusFilter, setStatusFilter] = useState<string>("all");
  const [dialogOpen, setDialogOpen] = useState(false);
  const [creating, setCreating] = useState(false);
  const { toast } = useToast();

  // New loan form state
  const [newLoan, setNewLoan] = useState<CreateLoanData>({
    borrower: "",
    lender: "State Bank of India",
    currency: "INR",
    amount: 0,
    start_date: new Date().toISOString().split("T")[0],
    maturity_date: "",
  });

  // Fetch loans from API
  const fetchLoans = async () => {
    setLoading(true);
    try {
      const response = await loansApi.list(1, 100, searchTerm || undefined);
      setLoans(response.items);
    } catch (error) {
      console.error("Failed to fetch loans:", error);
      toast({
        title: "Failed to load loans",
        description: "Using sample data. Please login first.",
        variant: "destructive",
      });
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchLoans();
  }, []);

  // Filter loans by status
  const filteredLoans = loans.filter((loan) => {
    if (statusFilter !== "all" && loan.status !== statusFilter) {
      return false;
    }
    if (searchTerm && !loan.borrower.toLowerCase().includes(searchTerm.toLowerCase())) {
      return false;
    }
    return true;
  });

  // Create new loan
  const handleCreateLoan = async () => {
    if (!newLoan.borrower || !newLoan.maturity_date || newLoan.amount <= 0) {
      toast({
        title: "Validation error",
        description: "Please fill all required fields",
        variant: "destructive",
      });
      return;
    }

    setCreating(true);
    try {
      await loansApi.create(newLoan);
      toast({
        title: "Loan created",
        description: `New loan for ${newLoan.borrower} created successfully`,
      });
      setDialogOpen(false);
      setNewLoan({
        borrower: "",
        lender: "State Bank of India",
        currency: "INR",
        amount: 0,
        start_date: new Date().toISOString().split("T")[0],
        maturity_date: "",
      });
      fetchLoans();
    } catch (error) {
      toast({
        title: "Failed to create loan",
        description: error instanceof Error ? error.message : "Unknown error",
        variant: "destructive",
      });
    } finally {
      setCreating(false);
    }
  };

  return (
    <div className="space-y-6 animate-fade-in">
      {/* Page Header */}
      <div className="page-header">
        <div>
          <h1 className="page-title">Loans</h1>
          <p className="page-subtitle">Manage and monitor your loan portfolio</p>
        </div>
        <div className="flex gap-3">
          <Button variant="outline" size="sm">
            <Download className="h-4 w-4 mr-2" />
            Export
          </Button>
          <Dialog open={dialogOpen} onOpenChange={setDialogOpen}>
            <DialogTrigger asChild>
              <Button size="sm">
                <Plus className="h-4 w-4 mr-2" />
                New Loan
              </Button>
            </DialogTrigger>
            <DialogContent className="sm:max-w-[500px]">
              <DialogHeader>
                <DialogTitle>Create New Loan</DialogTitle>
              </DialogHeader>
              <div className="space-y-4 py-4">
                <div className="space-y-2">
                  <Label htmlFor="borrower">Borrower Name *</Label>
                  <Input
                    id="borrower"
                    placeholder="e.g. Tata Motors Limited"
                    value={newLoan.borrower}
                    onChange={(e) =>
                      setNewLoan({ ...newLoan, borrower: e.target.value })
                    }
                  />
                </div>
                <div className="space-y-2">
                  <Label htmlFor="lender">Lender</Label>
                  <Input
                    id="lender"
                    placeholder="e.g. State Bank of India"
                    value={newLoan.lender}
                    onChange={(e) =>
                      setNewLoan({ ...newLoan, lender: e.target.value })
                    }
                  />
                </div>
                <div className="grid grid-cols-2 gap-4">
                  <div className="space-y-2">
                    <Label htmlFor="amount">Amount (₹) *</Label>
                    <Input
                      id="amount"
                      type="number"
                      placeholder="e.g. 50000000"
                      value={newLoan.amount || ""}
                      onChange={(e) =>
                        setNewLoan({ ...newLoan, amount: Number(e.target.value) })
                      }
                    />
                  </div>
                  <div className="space-y-2">
                    <Label htmlFor="currency">Currency</Label>
                    <Select
                      value={newLoan.currency}
                      onValueChange={(v) => setNewLoan({ ...newLoan, currency: v })}
                    >
                      <SelectTrigger>
                        <SelectValue />
                      </SelectTrigger>
                      <SelectContent>
                        <SelectItem value="INR">INR</SelectItem>
                        <SelectItem value="USD">USD</SelectItem>
                      </SelectContent>
                    </Select>
                  </div>
                </div>
                <div className="grid grid-cols-2 gap-4">
                  <div className="space-y-2">
                    <Label htmlFor="start_date">Start Date *</Label>
                    <Input
                      id="start_date"
                      type="date"
                      value={newLoan.start_date}
                      onChange={(e) =>
                        setNewLoan({ ...newLoan, start_date: e.target.value })
                      }
                    />
                  </div>
                  <div className="space-y-2">
                    <Label htmlFor="maturity_date">Maturity Date *</Label>
                    <Input
                      id="maturity_date"
                      type="date"
                      value={newLoan.maturity_date}
                      onChange={(e) =>
                        setNewLoan({ ...newLoan, maturity_date: e.target.value })
                      }
                    />
                  </div>
                </div>
                <Button
                  className="w-full mt-4"
                  onClick={handleCreateLoan}
                  disabled={creating}
                >
                  {creating ? (
                    <>
                      <Loader2 className="h-4 w-4 mr-2 animate-spin" />
                      Creating...
                    </>
                  ) : (
                    "Create Loan"
                  )}
                </Button>
              </div>
            </DialogContent>
          </Dialog>
        </div>
      </div>

      {/* Filters */}
      <div className="flex flex-col sm:flex-row gap-4">
        <div className="relative flex-1">
          <Search className="absolute left-3 top-1/2 -translate-y-1/2 h-4 w-4 text-muted-foreground" />
          <Input
            placeholder="Search by borrower or loan ID..."
            className="pl-9"
            value={searchTerm}
            onChange={(e) => setSearchTerm(e.target.value)}
          />
        </div>
        <Select value={statusFilter} onValueChange={setStatusFilter}>
          <SelectTrigger className="w-[140px]">
            <SelectValue placeholder="All Status" />
          </SelectTrigger>
          <SelectContent>
            <SelectItem value="all">All Status</SelectItem>
            <SelectItem value="ACTIVE">Active</SelectItem>
            <SelectItem value="PENDING">Pending</SelectItem>
            <SelectItem value="CLOSED">Closed</SelectItem>
          </SelectContent>
        </Select>
      </div>

      {/* Loans Table */}
      <div className="bg-card rounded-lg border overflow-hidden">
        {loading ? (
          <div className="flex items-center justify-center py-12">
            <Loader2 className="h-8 w-8 animate-spin text-muted-foreground" />
          </div>
        ) : (
          <table className="data-table">
            <thead>
              <tr>
                <th>LOAN ID</th>
                <th>BORROWER</th>
                <th>LENDER</th>
                <th className="text-right">AMOUNT</th>
                <th>MATURITY</th>
                <th>STATUS</th>
                <th></th>
              </tr>
            </thead>
            <tbody>
              {filteredLoans.length === 0 ? (
                <tr>
                  <td colSpan={7} className="text-center py-8 text-muted-foreground">
                    {searchTerm || statusFilter !== "all"
                      ? "No loans match your filters"
                      : "No loans found. Create one to get started!"}
                  </td>
                </tr>
              ) : (
                filteredLoans.map((loan) => (
                  <tr key={loan.id}>
                    <td className="font-mono text-sm">{loan.id.substring(0, 12)}</td>
                    <td className="font-medium">{loan.borrower}</td>
                    <td className="text-muted-foreground">{loan.lender}</td>
                    <td className="text-right font-medium">
                      {formatINR(Number(loan.amount))}
                    </td>
                    <td className="text-muted-foreground">
                      {new Date(loan.maturity_date).toLocaleDateString("en-IN", {
                        year: "numeric",
                        month: "short",
                        day: "numeric",
                      })}
                    </td>
                    <td>
                      <StatusBadge status={statusMap[loan.status] || "pending"} />
                    </td>
                    <td>
                      <Link
                        to={`/loans/${loan.id}`}
                        className="inline-flex items-center text-sm text-primary hover:underline"
                      >
                        View <ExternalLink className="h-3 w-3 ml-1" />
                      </Link>
                    </td>
                  </tr>
                ))
              )}
            </tbody>
          </table>
        )}
      </div>
    </div>
  );
}
