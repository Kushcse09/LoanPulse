import { useState } from "react";
import { Button } from "@/components/ui/button";
import { StatusBadge } from "@/components/ui/StatusBadge";
import { ChevronLeft, ChevronRight, Calendar as CalendarIcon } from "lucide-react";

// Generate calendar days
const generateCalendarDays = (year: number, month: number) => {
  const firstDay = new Date(year, month, 1);
  const lastDay = new Date(year, month + 1, 0);
  const daysInMonth = lastDay.getDate();
  const startingDay = firstDay.getDay();

  const days = [];

  // Add empty cells for days before the first of the month
  for (let i = 0; i < startingDay; i++) {
    days.push({ day: null, events: [] });
  }

  // Add days of the month
  for (let day = 1; day <= daysInMonth; day++) {
    days.push({ day, events: getEventsForDay(year, month, day) });
  }

  return days;
};

// Mock events data
const getEventsForDay = (year: number, month: number, day: number) => {
  const events: Array<{
    id: number;
    title: string;
    type: "payment" | "document" | "compliance";
    status: "pending" | "overdue" | "compliant";
  }> = [];

  // Add some mock events for January 2026
  if (month === 0 && year === 2026) { // January 2026
    if (day === 15) {
      events.push(
        { id: 1, title: "Tata Motors - Principal", type: "payment", status: "pending" },
        { id: 2, title: "Tata Motors - Interest", type: "payment", status: "pending" }
      );
    }
    if (day === 18) {
      events.push({ id: 3, title: "Infosys - Interest", type: "payment", status: "pending" });
    }
    if (day === 10) {
      events.push({ id: 4, title: "Mahindra - Financials", type: "document", status: "overdue" });
    }
    if (day === 20) {
      events.push({ id: 5, title: "DLF Ltd - Compliance", type: "compliance", status: "pending" });
    }
    if (day === 22) {
      events.push({ id: 6, title: "Adani Ports - Insurance", type: "compliance", status: "pending" });
    }
    if (day === 31) {
      events.push({ id: 7, title: "Reliance - Principal", type: "payment", status: "pending" });
    }
  }

  return events;
};

const monthNames = [
  "January", "February", "March", "April", "May", "June",
  "July", "August", "September", "October", "November", "December"
];

const dayNames = ["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"];

export default function CalendarView() {
  const [currentDate, setCurrentDate] = useState(new Date(2026, 0, 1)); // January 2026

  const year = currentDate.getFullYear();
  const month = currentDate.getMonth();
  const days = generateCalendarDays(year, month);

  const goToPrevMonth = () => {
    setCurrentDate(new Date(year, month - 1, 1));
  };

  const goToNextMonth = () => {
    setCurrentDate(new Date(year, month + 1, 1));
  };

  const goToToday = () => {
    setCurrentDate(new Date(2026, 0, 1)); // January 2026 for demo
  };

  const getEventTypeColor = (type: string) => {
    switch (type) {
      case "payment":
        return "bg-primary/10 text-primary border-l-primary";
      case "document":
        return "bg-amber-50 text-amber-700 border-l-amber-500";
      case "compliance":
        return "bg-green-50 text-green-700 border-l-green-500";
      default:
        return "bg-muted text-muted-foreground border-l-muted-foreground";
    }
  };

  return (
    <div className="space-y-6 animate-fade-in">
      {/* Page Header */}
      <div className="page-header">
        <div>
          <h1 className="page-title">Calendar</h1>
          <p className="page-subtitle">Monthly view of obligation deadlines</p>
        </div>
        <div className="flex gap-3">
          <Button variant="outline" size="sm" onClick={goToToday}>
            <CalendarIcon className="h-4 w-4 mr-2" />
            Today
          </Button>
        </div>
      </div>

      {/* Legend */}
      <div className="flex gap-6 text-sm">
        <div className="flex items-center gap-2">
          <div className="w-3 h-3 rounded bg-primary" />
          <span className="text-muted-foreground">Payments</span>
        </div>
        <div className="flex items-center gap-2">
          <div className="w-3 h-3 rounded bg-amber-500" />
          <span className="text-muted-foreground">Documents</span>
        </div>
        <div className="flex items-center gap-2">
          <div className="w-3 h-3 rounded bg-green-500" />
          <span className="text-muted-foreground">Compliance</span>
        </div>
      </div>

      {/* Calendar */}
      <div className="bg-card rounded-lg border overflow-hidden">
        {/* Calendar Header */}
        <div className="flex items-center justify-between p-4 border-b">
          <Button variant="ghost" size="sm" onClick={goToPrevMonth}>
            <ChevronLeft className="h-4 w-4" />
          </Button>
          <h2 className="text-lg font-semibold">
            {monthNames[month]} {year}
          </h2>
          <Button variant="ghost" size="sm" onClick={goToNextMonth}>
            <ChevronRight className="h-4 w-4" />
          </Button>
        </div>

        {/* Day Names */}
        <div className="grid grid-cols-7 border-b">
          {dayNames.map((day) => (
            <div
              key={day}
              className="py-3 text-center text-sm font-medium text-muted-foreground bg-muted/30"
            >
              {day}
            </div>
          ))}
        </div>

        {/* Calendar Grid */}
        <div className="grid grid-cols-7">
          {days.map((dayData, index) => (
            <div
              key={index}
              className={`min-h-[120px] p-2 border-r border-b last:border-r-0 ${dayData.day === null ? "bg-muted/20" : "bg-card hover:bg-muted/20"
                }`}
            >
              {dayData.day && (
                <>
                  <span
                    className={`inline-flex items-center justify-center w-7 h-7 text-sm rounded-full ${dayData.day === 14
                        ? "bg-primary text-primary-foreground font-medium"
                        : "text-foreground"
                      }`}
                  >
                    {dayData.day}
                  </span>
                  <div className="mt-1 space-y-1">
                    {dayData.events.map((event) => (
                      <div
                        key={event.id}
                        className={`text-xs px-2 py-1 rounded border-l-2 truncate cursor-pointer hover:opacity-80 ${getEventTypeColor(event.type)}`}
                        title={event.title}
                      >
                        {event.title}
                      </div>
                    ))}
                  </div>
                </>
              )}
            </div>
          ))}
        </div>
      </div>

      {/* Upcoming This Week */}
      <div className="bg-card rounded-lg border">
        <div className="p-5 border-b">
          <h3 className="font-medium">Upcoming This Week</h3>
        </div>
        <div className="divide-y">
          <div className="p-4 flex items-center justify-between hover:bg-muted/30">
            <div className="flex items-center gap-4">
              <div className="w-12 text-center">
                <p className="text-xs text-muted-foreground uppercase">Jan</p>
                <p className="text-lg font-semibold">15</p>
              </div>
              <div>
                <p className="font-medium">Tata Motors - Principal Payment</p>
                <p className="text-sm text-muted-foreground">₹20,00,00,000</p>
              </div>
            </div>
            <StatusBadge status="pending" />
          </div>
          <div className="p-4 flex items-center justify-between hover:bg-muted/30">
            <div className="flex items-center gap-4">
              <div className="w-12 text-center">
                <p className="text-xs text-muted-foreground uppercase">Jan</p>
                <p className="text-lg font-semibold">15</p>
              </div>
              <div>
                <p className="font-medium">Tata Motors - Interest Payment</p>
                <p className="text-sm text-muted-foreground">₹1,16,00,000</p>
              </div>
            </div>
            <StatusBadge status="pending" />
          </div>
          <div className="p-4 flex items-center justify-between hover:bg-muted/30">
            <div className="flex items-center gap-4">
              <div className="w-12 text-center">
                <p className="text-xs text-muted-foreground uppercase">Jan</p>
                <p className="text-lg font-semibold">18</p>
              </div>
              <div>
                <p className="font-medium">Infosys - Interest Payment</p>
                <p className="text-sm text-muted-foreground">₹1,00,00,000</p>
              </div>
            </div>
            <StatusBadge status="pending" />
          </div>
        </div>
      </div>
    </div>
  );
}
