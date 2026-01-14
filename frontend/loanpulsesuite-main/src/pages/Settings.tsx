import { Button } from "@/components/ui/button";
import { Input } from "@/components/ui/input";
import { Label } from "@/components/ui/label";
import { Switch } from "@/components/ui/switch";
import {
  Select,
  SelectContent,
  SelectItem,
  SelectTrigger,
  SelectValue,
} from "@/components/ui/select";
import { Tabs, TabsContent, TabsList, TabsTrigger } from "@/components/ui/tabs";
import { User, Bell, Shield, Building2 } from "lucide-react";

export default function Settings() {
  return (
    <div className="space-y-6 animate-fade-in max-w-4xl">
      {/* Page Header */}
      <div className="page-header">
        <div>
          <h1 className="page-title">Settings</h1>
          <p className="page-subtitle">Manage your account and application preferences</p>
        </div>
      </div>

      <Tabs defaultValue="profile" className="space-y-6">
        <TabsList className="bg-muted/50 p-1">
          <TabsTrigger value="profile" className="gap-2">
            <User className="h-4 w-4" />
            Profile
          </TabsTrigger>
          <TabsTrigger value="notifications" className="gap-2">
            <Bell className="h-4 w-4" />
            Notifications
          </TabsTrigger>
          <TabsTrigger value="security" className="gap-2">
            <Shield className="h-4 w-4" />
            Security
          </TabsTrigger>
          <TabsTrigger value="organization" className="gap-2">
            <Building2 className="h-4 w-4" />
            Organization
          </TabsTrigger>
        </TabsList>

        {/* Profile Tab */}
        <TabsContent value="profile">
          <div className="bg-card rounded-lg border">
            <div className="p-5 border-b">
              <h3 className="font-medium">Profile Information</h3>
              <p className="text-sm text-muted-foreground mt-1">
                Update your account details and preferences
              </p>
            </div>
            <div className="p-5 space-y-6">
              <div className="grid grid-cols-2 gap-4">
                <div className="space-y-2">
                  <Label>First Name</Label>
                  <Input defaultValue="Priya" />
                </div>
                <div className="space-y-2">
                  <Label>Last Name</Label>
                  <Input defaultValue="Sharma" />
                </div>
              </div>
              <div className="space-y-2">
                <Label>Email</Label>
                <Input type="email" defaultValue="priya.sharma@loanpulse.in" />
              </div>
              <div className="space-y-2">
                <Label>Role</Label>
                <Select defaultValue="loan_ops">
                  <SelectTrigger>
                    <SelectValue />
                  </SelectTrigger>
                  <SelectContent>
                    <SelectItem value="loan_ops">Loan Operations Manager</SelectItem>
                    <SelectItem value="credit_risk">Credit Risk Manager</SelectItem>
                    <SelectItem value="compliance">Compliance Officer</SelectItem>
                  </SelectContent>
                </Select>
              </div>
              <div className="space-y-2">
                <Label>Timezone</Label>
                <Select defaultValue="ist">
                  <SelectTrigger>
                    <SelectValue />
                  </SelectTrigger>
                  <SelectContent>
                    <SelectItem value="ist">Indian Standard Time (IST)</SelectItem>
                    <SelectItem value="est">Eastern Time (ET)</SelectItem>
                    <SelectItem value="pst">Pacific Time (PT)</SelectItem>
                    <SelectItem value="gmt">Greenwich Mean Time (GMT)</SelectItem>
                  </SelectContent>
                </Select>
              </div>
              <div className="flex justify-end">
                <Button>Save Changes</Button>
              </div>
            </div>
          </div>
        </TabsContent>

        {/* Notifications Tab */}
        <TabsContent value="notifications">
          <div className="bg-card rounded-lg border">
            <div className="p-5 border-b">
              <h3 className="font-medium">Notification Preferences</h3>
              <p className="text-sm text-muted-foreground mt-1">
                Configure how you receive alerts and updates
              </p>
            </div>
            <div className="divide-y">
              <div className="p-5 flex items-center justify-between">
                <div>
                  <p className="font-medium">Obligation Reminders</p>
                  <p className="text-sm text-muted-foreground">
                    Receive reminders for upcoming obligation deadlines
                  </p>
                </div>
                <Switch defaultChecked />
              </div>
              <div className="p-5 flex items-center justify-between">
                <div>
                  <p className="font-medium">Covenant Alerts</p>
                  <p className="text-sm text-muted-foreground">
                    Get notified when covenant thresholds are approached or breached
                  </p>
                </div>
                <Switch defaultChecked />
              </div>
              <div className="p-5 flex items-center justify-between">
                <div>
                  <p className="font-medium">Document Uploads</p>
                  <p className="text-sm text-muted-foreground">
                    Notify when new documents are uploaded to loans you manage
                  </p>
                </div>
                <Switch defaultChecked />
              </div>
              <div className="p-5 flex items-center justify-between">
                <div>
                  <p className="font-medium">Weekly Summary</p>
                  <p className="text-sm text-muted-foreground">
                    Receive a weekly summary of portfolio status
                  </p>
                </div>
                <Switch />
              </div>
              <div className="p-5 flex items-center justify-between">
                <div>
                  <p className="font-medium">Email Notifications</p>
                  <p className="text-sm text-muted-foreground">
                    Receive notifications via email in addition to in-app
                  </p>
                </div>
                <Switch defaultChecked />
              </div>
            </div>
          </div>
        </TabsContent>

        {/* Security Tab */}
        <TabsContent value="security">
          <div className="space-y-6">
            <div className="bg-card rounded-lg border">
              <div className="p-5 border-b">
                <h3 className="font-medium">Change Password</h3>
              </div>
              <div className="p-5 space-y-4">
                <div className="space-y-2">
                  <Label>Current Password</Label>
                  <Input type="password" />
                </div>
                <div className="space-y-2">
                  <Label>New Password</Label>
                  <Input type="password" />
                </div>
                <div className="space-y-2">
                  <Label>Confirm New Password</Label>
                  <Input type="password" />
                </div>
                <Button>Update Password</Button>
              </div>
            </div>

            <div className="bg-card rounded-lg border">
              <div className="p-5 border-b">
                <h3 className="font-medium">Two-Factor Authentication</h3>
              </div>
              <div className="p-5 flex items-center justify-between">
                <div>
                  <p className="font-medium">Enable 2FA</p>
                  <p className="text-sm text-muted-foreground">
                    Add an extra layer of security to your account
                  </p>
                </div>
                <Button variant="outline">Configure</Button>
              </div>
            </div>

            <div className="bg-card rounded-lg border">
              <div className="p-5 border-b">
                <h3 className="font-medium">Active Sessions</h3>
              </div>
              <div className="p-5">
                <div className="flex items-center justify-between">
                  <div>
                    <p className="font-medium">Current Session</p>
                    <p className="text-sm text-muted-foreground">
                      Chrome on Windows • Mumbai, IN
                    </p>
                  </div>
                  <span className="text-sm text-green-600">Active now</span>
                </div>
              </div>
            </div>
          </div>
        </TabsContent>

        {/* Organization Tab */}
        <TabsContent value="organization">
          <div className="bg-card rounded-lg border">
            <div className="p-5 border-b">
              <h3 className="font-medium">Organization Settings</h3>
              <p className="text-sm text-muted-foreground mt-1">
                Configure organization-wide preferences
              </p>
            </div>
            <div className="p-5 space-y-6">
              <div className="space-y-2">
                <Label>Organization Name</Label>
                <Input defaultValue="LoanPulse Financial Technologies" />
              </div>
              <div className="space-y-2">
                <Label>Default Currency</Label>
                <Select defaultValue="inr">
                  <SelectTrigger>
                    <SelectValue />
                  </SelectTrigger>
                  <SelectContent>
                    <SelectItem value="inr">INR - Indian Rupee</SelectItem>
                    <SelectItem value="usd">USD - US Dollar</SelectItem>
                    <SelectItem value="eur">EUR - Euro</SelectItem>
                  </SelectContent>
                </Select>
              </div>
              <div className="space-y-2">
                <Label>Fiscal Year End</Label>
                <Select defaultValue="dec">
                  <SelectTrigger>
                    <SelectValue />
                  </SelectTrigger>
                  <SelectContent>
                    <SelectItem value="dec">December 31</SelectItem>
                    <SelectItem value="jun">June 30</SelectItem>
                    <SelectItem value="mar">March 31</SelectItem>
                  </SelectContent>
                </Select>
              </div>
              <div className="flex justify-end">
                <Button>Save Changes</Button>
              </div>
            </div>
          </div>
        </TabsContent>
      </Tabs>
    </div>
  );
}
