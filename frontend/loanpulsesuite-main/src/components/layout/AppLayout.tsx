import { Outlet, useNavigate } from "react-router-dom";
import { AppSidebar } from "./AppSidebar";
import { AppHeader } from "./AppHeader";

const mockUser = {
  name: "Priya Sharma",
  role: "Loan Operations Manager",
  initials: "PS",
};

export function AppLayout() {
  const navigate = useNavigate();

  const handleLogout = () => {
    navigate("/login");
  };

  return (
    <div className="flex h-screen w-full bg-muted/30">
      <AppSidebar onLogout={handleLogout} />
      <div className="flex flex-col flex-1 overflow-hidden">
        <AppHeader user={mockUser} />
        <main className="flex-1 overflow-auto p-6">
          <Outlet />
        </main>
      </div>
    </div>
  );
}
