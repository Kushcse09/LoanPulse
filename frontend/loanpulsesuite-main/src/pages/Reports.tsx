import { Button } from "@/components/ui/button";
import {
  Select,
  SelectContent,
  SelectItem,
  SelectTrigger,
  SelectValue,
} from "@/components/ui/select";
import { Download, FileText, BarChart3, Shield, Calendar } from "lucide-react";

const reportTypes = [
  {
    id: "compliance-summary",
    title: "Compliance Summary Report",
    description: "Overview of all loan compliance status, covenant calculations, and risk ratings",
    icon: Shield,
    lastGenerated: "Jan 10, 2026",
  },
  {
    id: "obligation-tracker",
    title: "Obligation Tracker Report",
    description: "Complete list of upcoming and past due obligations across the portfolio",
    icon: Calendar,
    lastGenerated: "Jan 12, 2026",
  },
  {
    id: "portfolio-analysis",
    title: "Portfolio Analysis Report",
    description: "Detailed breakdown of loan portfolio by sector, risk, and performance metrics",
    icon: BarChart3,
    lastGenerated: "Jan 8, 2026",
  },
  {
    id: "covenant-status",
    title: "Covenant Status Report",
    description: "Current covenant compliance status for all active loans",
    icon: FileText,
    lastGenerated: "Jan 11, 2026",
  },
];

const complianceSummary = [
  { category: "Total Active Loans", value: "247" },
  { category: "Compliant Loans", value: "189", percentage: "76.5%" },
  { category: "Under Review", value: "54", percentage: "21.9%" },
  { category: "Non-Compliant", value: "4", percentage: "1.6%" },
];

const sectorBreakdown = [
  { sector: "Manufacturing", count: 45, value: "₹2,560 Cr", compliance: "92%" },
  { sector: "Real Estate", count: 38, value: "₹4,640 Cr", compliance: "89%" },
  { sector: "Technology", count: 52, value: "₹1,440 Cr", compliance: "96%" },
  { sector: "Healthcare", count: 28, value: "₹1,920 Cr", compliance: "85%" },
  { sector: "Energy", count: 24, value: "₹3,360 Cr", compliance: "88%" },
  { sector: "Other", count: 60, value: "₹3,680 Cr", compliance: "90%" },
];

export default function Reports() {
  return (
    <div className="space-y-6 animate-fade-in">
      {/* Page Header */}
      <div className="page-header">
        <div>
          <h1 className="page-title">Reports</h1>
          <p className="page-subtitle">Generate and export compliance reports</p>
        </div>
        <div className="flex gap-3">
          <Select defaultValue="jan-2026">
            <SelectTrigger className="w-[160px]">
              <SelectValue placeholder="Select period" />
            </SelectTrigger>
            <SelectContent>
              <SelectItem value="jan-2026">January 2026</SelectItem>
              <SelectItem value="dec-2025">December 2025</SelectItem>
              <SelectItem value="nov-2025">November 2025</SelectItem>
              <SelectItem value="q4-2025">Q4 2025</SelectItem>
              <SelectItem value="2025">Full Year 2025</SelectItem>
            </SelectContent>
          </Select>
        </div>
      </div>

      {/* Report Types */}
      <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
        {reportTypes.map((report) => (
          <div
            key={report.id}
            className="bg-card rounded-lg border p-5 hover:shadow-enterprise-md transition-shadow"
          >
            <div className="flex items-start gap-4">
              <div className="p-3 rounded-lg bg-primary/10">
                <report.icon className="h-5 w-5 text-primary" />
              </div>
              <div className="flex-1">
                <h3 className="font-medium">{report.title}</h3>
                <p className="text-sm text-muted-foreground mt-1">
                  {report.description}
                </p>
                <div className="flex items-center justify-between mt-4">
                  <span className="text-xs text-muted-foreground">
                    Last generated: {report.lastGenerated}
                  </span>
                  <Button size="sm" variant="outline">
                    <Download className="h-4 w-4 mr-2" />
                    Export
                  </Button>
                </div>
              </div>
            </div>
          </div>
        ))}
      </div>

      {/* Compliance Summary Preview */}
      <div className="bg-card rounded-lg border">
        <div className="flex items-center justify-between p-5 border-b">
          <div>
            <h3 className="font-medium">Compliance Summary - January 2026</h3>
            <p className="text-sm text-muted-foreground mt-1">
              Preview of the compliance summary report
            </p>
          </div>
          <Button>
            <Download className="h-4 w-4 mr-2" />
            Export Full Report
          </Button>
        </div>

        {/* Summary Stats */}
        <div className="grid grid-cols-4 gap-px bg-border">
          {complianceSummary.map((item) => (
            <div key={item.category} className="bg-card p-4">
              <p className="text-sm text-muted-foreground">{item.category}</p>
              <div className="flex items-baseline gap-2 mt-1">
                <span className="text-2xl font-semibold">{item.value}</span>
                {item.percentage && (
                  <span className="text-sm text-muted-foreground">
                    ({item.percentage})
                  </span>
                )}
              </div>
            </div>
          ))}
        </div>

        {/* Sector Breakdown */}
        <div className="p-5 border-t">
          <h4 className="font-medium mb-4">Portfolio by Sector</h4>
          <table className="data-table">
            <thead>
              <tr>
                <th>Sector</th>
                <th className="text-right">Loans</th>
                <th className="text-right">Total Value</th>
                <th className="text-right">Compliance Rate</th>
              </tr>
            </thead>
            <tbody>
              {sectorBreakdown.map((sector) => (
                <tr key={sector.sector}>
                  <td className="font-medium">{sector.sector}</td>
                  <td className="text-right">{sector.count}</td>
                  <td className="text-right">{sector.value}</td>
                  <td className="text-right">
                    <span
                      className={
                        parseInt(sector.compliance) >= 90
                          ? "text-green-600"
                          : parseInt(sector.compliance) >= 85
                            ? "text-amber-600"
                            : "text-red-600"
                      }
                    >
                      {sector.compliance}
                    </span>
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>

        {/* Risk Distribution */}
        <div className="p-5 border-t">
          <h4 className="font-medium mb-4">Risk Distribution</h4>
          <div className="flex gap-4">
            <div className="flex-1">
              <div className="flex items-center justify-between mb-2">
                <span className="text-sm text-muted-foreground">Low Risk</span>
                <span className="text-sm font-medium">189 loans (76.5%)</span>
              </div>
              <div className="h-3 bg-muted rounded-full overflow-hidden">
                <div
                  className="h-full bg-green-500 rounded-full"
                  style={{ width: "76.5%" }}
                />
              </div>
            </div>
            <div className="flex-1">
              <div className="flex items-center justify-between mb-2">
                <span className="text-sm text-muted-foreground">Medium Risk</span>
                <span className="text-sm font-medium">54 loans (21.9%)</span>
              </div>
              <div className="h-3 bg-muted rounded-full overflow-hidden">
                <div
                  className="h-full bg-amber-500 rounded-full"
                  style={{ width: "21.9%" }}
                />
              </div>
            </div>
            <div className="flex-1">
              <div className="flex items-center justify-between mb-2">
                <span className="text-sm text-muted-foreground">High Risk</span>
                <span className="text-sm font-medium">4 loans (1.6%)</span>
              </div>
              <div className="h-3 bg-muted rounded-full overflow-hidden">
                <div
                  className="h-full bg-red-500 rounded-full"
                  style={{ width: "1.6%" }}
                />
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}
