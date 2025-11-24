import { NavLink, Outlet } from 'react-router-dom';
import { LayoutDashboard, KanbanSquare, ListTodo, AlertCircle, Moon, Sun, LogOut, ChevronLeft, ChevronRight } from 'lucide-react';
import { useTranslation } from 'react-i18next';
import { useAppStore } from '../store/useAppStore';
import { cn, Avatar } from './ui';
import { CommandPalette } from './CommandPalette';
import { ToastProvider } from './ui/ToastNotification';
import { TaskDetailModal } from './TaskDetailModal';

export function AppShell() {
  const { isSidebarCollapsed, toggleSidebar, theme, setTheme } = useAppStore();
  const { t } = useTranslation();

  const navigation = [
    { name: t('dashboard'), href: '/', icon: LayoutDashboard },
    { name: t('activeSprint'), href: '/board', icon: KanbanSquare },
    { name: t('backlog'), href: '/backlog', icon: ListTodo },
    { name: t('issues'), href: '/issues', icon: AlertCircle },
  ];

  return (
    <ToastProvider>
      <div className={cn("min-h-screen flex bg-slate-50 dark:bg-slate-900 transition-colors duration-200", theme === 'dark' ? 'dark' : '')}>
        <aside
          className={cn(
            "fixed inset-y-0 left-0 z-40 bg-white border-r border-slate-200 shadow-sm transition-all duration-300 ease-in-out dark:bg-slate-950 dark:border-slate-800 flex flex-col",
            isSidebarCollapsed ? "w-16" : "w-64"
          )}
        >
          <div className="flex h-16 items-center px-4 border-b border-slate-100 dark:border-slate-800 justify-between">
            <div className={cn("flex items-center gap-3 overflow-hidden whitespace-nowrap", isSidebarCollapsed && "justify-center w-full")}>
              <div className="h-8 w-8 rounded-lg bg-indigo-600 flex items-center justify-center shrink-0">
                <span className="text-white font-bold text-lg">J</span>
              </div>
              {!isSidebarCollapsed && <span className="font-bold text-lg text-slate-800 dark:text-slate-100">JulesApp</span>}
            </div>
            {!isSidebarCollapsed && (
              <button onClick={toggleSidebar} className="p-1.5 rounded-md text-slate-400 hover:text-slate-600 hover:bg-slate-100 dark:hover:bg-slate-800">
                <ChevronLeft className="h-4 w-4" />
              </button>
            )}
          </div>

          <nav className="flex-1 overflow-y-auto py-4 gap-1 flex flex-col px-3">
            {navigation.map((item) => (
              <NavLink
                key={item.href}
                to={item.href}
                className={({ isActive }) => cn(
                  "flex items-center gap-3 rounded-md px-3 py-2 text-sm font-medium transition-colors",
                  isActive
                    ? "bg-indigo-50 text-indigo-700 dark:bg-indigo-500/10 dark:text-indigo-400"
                    : "text-slate-600 hover:bg-slate-100 hover:text-slate-900 dark:text-slate-400 dark:hover:bg-slate-800 dark:hover:text-slate-200",
                  isSidebarCollapsed && "justify-center px-2"
                )}
                title={isSidebarCollapsed ? item.name : undefined}
              >
                <item.icon className="h-5 w-5 shrink-0" />
                {!isSidebarCollapsed && <span>{item.name}</span>}
              </NavLink>
            ))}

             {isSidebarCollapsed && (
              <button onClick={toggleSidebar} className="flex items-center justify-center gap-3 rounded-md px-3 py-2 text-sm font-medium text-slate-600 hover:bg-slate-100 mt-2 dark:text-slate-400 dark:hover:bg-slate-800">
                <ChevronRight className="h-5 w-5" />
              </button>
            )}
          </nav>

          <div className="border-t border-slate-100 p-4 dark:border-slate-800">
             <div className={cn("flex items-center gap-3", isSidebarCollapsed ? "flex-col" : "")}>
                <Avatar fallback="ME" className="h-9 w-9 bg-indigo-100 text-indigo-600" />
                {!isSidebarCollapsed && (
                   <div className="flex-1 min-w-0">
                      <p className="text-sm font-medium text-slate-900 truncate dark:text-slate-200">Engineer</p>
                      <p className="text-xs text-slate-500 truncate">eng@example.com</p>
                   </div>
                )}
             </div>
             
             <div className={cn("mt-4 flex items-center", isSidebarCollapsed ? "flex-col gap-4" : "justify-between")}>
                <button
                   onClick={() => setTheme(theme === 'light' ? 'dark' : 'light')}
                   className="rounded-md p-2 text-slate-500 hover:bg-slate-100 hover:text-slate-900 dark:hover:bg-slate-800 dark:text-slate-400"
                   title="Toggle Theme"
                >
                   {theme === 'light' ? <Moon className="h-5 w-5" /> : <Sun className="h-5 w-5" />}
                </button>
                <button
                   className="rounded-md p-2 text-slate-500 hover:bg-slate-100 hover:text-red-600 dark:hover:bg-slate-800 dark:text-slate-400"
                   title={t('logout')}
                >
                   <LogOut className="h-5 w-5" />
                </button>
             </div>
          </div>
        </aside>

        <main 
          className={cn(
            "flex-1 transition-all duration-300 ease-in-out min-w-0",
            isSidebarCollapsed ? "ml-16" : "ml-64"
          )}
        >
          <div className="h-full w-full p-6 md:p-8 max-w-[1600px] mx-auto">
             <Outlet />
          </div>
        </main>

        <CommandPalette />
        <TaskDetailModal />
      </div>
    </ToastProvider>
  );
}

