import { useQuery } from '@tanstack/react-query';
import { api } from '../services/api';
import { CheckCircle, Clock, AlertCircle, TrendingUp, Calendar, type LucideIcon } from 'lucide-react';
import { clsx } from 'clsx';
import { useTranslation } from 'react-i18next';
import { format } from 'date-fns';
import { useNavigate } from 'react-router-dom';
import { Avatar } from './ui';

function StatCard({ title, value, icon: Icon, trend, color }: { title: string, value: string | number, icon: LucideIcon, trend?: string, color: string }) {
  return (
    <div className="rounded-xl border border-slate-200 bg-white p-6 shadow-sm dark:bg-slate-900 dark:border-slate-800">
      <div className="flex items-center justify-between">
        <div>
          <p className="text-sm font-medium text-slate-500">{title}</p>
          <p className="mt-2 text-3xl font-bold text-slate-900 dark:text-white">{value}</p>
        </div>
        <div className={clsx("rounded-lg p-3", color)}>
          <Icon className="h-6 w-6 text-white" />
        </div>
      </div>
      {trend && (
        <div className="mt-4 flex items-center text-sm">
          <TrendingUp className="mr-1.5 h-4 w-4 text-green-500" />
          <span className="font-medium text-green-500">{trend}</span>
          <span className="ml-1.5 text-slate-500">vs last week</span>
        </div>
      )}
    </div>
  );
}

export function Dashboard() {
  const { t } = useTranslation();
  const navigate = useNavigate();
  const { data: tasks = [] } = useQuery({ queryKey: ['tasks'], queryFn: api.getTasks });

  const totalTasks = tasks.length;
  const completedTasks = tasks.filter(t => t.status === 'done').length;
  const urgentTasks = tasks.filter(t => t.priority === 'urgent').length;
  const inProgressTasks = tasks.filter(t => t.status === 'in-progress').length;

  const myTasks = tasks.filter(t => t.assigneeId === 'u1').slice(0, 5);

  return (
    <div className="space-y-8">
      <div>
        <h1 className="text-2xl font-bold text-slate-900 dark:text-white">{t('dashboard')}</h1>
        <p className="text-slate-500">Welcome back, here's what's happening today.</p>
      </div>

      <div className="grid gap-6 sm:grid-cols-2 lg:grid-cols-4">
        <StatCard 
           title="Total Tasks" 
           value={totalTasks} 
           icon={CheckCircle} 
           color="bg-indigo-500" 
           trend="+12%"
        />
        <StatCard 
           title="In Progress" 
           value={inProgressTasks} 
           icon={Clock} 
           color="bg-blue-500" 
        />
        <StatCard 
           title="Urgent" 
           value={urgentTasks} 
           icon={AlertCircle} 
           color="bg-red-500" 
        />
        <StatCard 
           title="Completed" 
           value={completedTasks} 
           icon={CheckCircle} 
           color="bg-green-500" 
           trend="+5%"
        />
      </div>

      <div className="grid gap-8 lg:grid-cols-3">
        <div className="lg:col-span-2 space-y-6">
           <div className="rounded-xl border border-slate-200 bg-white p-6 shadow-sm dark:bg-slate-900 dark:border-slate-800">
              <div className="flex items-center justify-between mb-6">
                 <h2 className="text-lg font-bold text-slate-900 dark:text-white">Sprint 42 Progress</h2>
                 <span className="text-sm text-slate-500">Ends in 4 days</span>
              </div>
              
              <div className="space-y-4">
                 <div className="flex items-center justify-between text-sm">
                    <span className="font-medium text-slate-700 dark:text-slate-300">Total Story Points</span>
                    <span className="font-bold text-slate-900 dark:text-white">48 / 60</span>
                 </div>
                 <div className="h-3 w-full rounded-full bg-slate-100 dark:bg-slate-800 overflow-hidden">
                    <div className="h-full w-[80%] rounded-full bg-indigo-600 transition-all duration-1000 ease-out" />
                 </div>
                 <div className="grid grid-cols-3 gap-4 pt-4">
                    <div className="text-center">
                       <p className="text-2xl font-bold text-slate-900 dark:text-white">12</p>
                       <p className="text-xs text-slate-500 uppercase">To Do</p>
                    </div>
                    <div className="text-center border-l border-slate-100 dark:border-slate-800">
                       <p className="text-2xl font-bold text-indigo-600">24</p>
                       <p className="text-xs text-slate-500 uppercase">In Progress</p>
                    </div>
                    <div className="text-center border-l border-slate-100 dark:border-slate-800">
                       <p className="text-2xl font-bold text-green-600">12</p>
                       <p className="text-xs text-slate-500 uppercase">Done</p>
                    </div>
                 </div>
              </div>
           </div>

           <div className="rounded-xl border border-slate-200 bg-white p-6 shadow-sm dark:bg-slate-900 dark:border-slate-800">
              <h2 className="text-lg font-bold text-slate-900 dark:text-white mb-4">Recent Activity</h2>
              <div className="space-y-4">
                 {[1, 2, 3].map((i) => (
                    <div key={i} className="flex gap-4 items-start">
                       <Avatar fallback={`U${i}`} className="h-8 w-8 mt-1" />
                       <div>
                          <p className="text-sm text-slate-800 dark:text-slate-200">
                             <span className="font-semibold">User {i}</span> commented on <span className="font-medium text-indigo-600">TASK-{100+i}</span>
                          </p>
                          <p className="text-xs text-slate-500">2 hours ago</p>
                       </div>
                    </div>
                 ))}
              </div>
           </div>
        </div>

        <div className="lg:col-span-1">
           <div className="rounded-xl border border-slate-200 bg-white p-6 shadow-sm dark:bg-slate-900 dark:border-slate-800 h-full">
              <div className="flex items-center justify-between mb-4">
                 <h2 className="text-lg font-bold text-slate-900 dark:text-white">My Tasks</h2>
                 <span className="flex items-center justify-center rounded-full bg-slate-100 px-2.5 py-0.5 text-xs font-medium text-slate-600 dark:bg-slate-800 dark:text-slate-400">
                    {myTasks.length}
                 </span>
              </div>
              
              <div className="space-y-3">
                 {myTasks.length === 0 ? (
                    <p className="text-sm text-slate-500">No active tasks.</p>
                 ) : (
                    myTasks.map(task => (
                       <div 
                         key={task.id} 
                         onClick={() => navigate(`?taskId=${task.id}`)}
                         className="group cursor-pointer rounded-lg border border-slate-100 bg-slate-50 p-3 transition-colors hover:border-indigo-200 hover:bg-white dark:border-slate-800 dark:bg-slate-900/50 dark:hover:border-indigo-900 dark:hover:bg-slate-800"
                       >
                          <div className="flex items-start justify-between">
                             <span className="text-xs font-mono text-slate-500">#{task.id}</span>
                             <span className={clsx("h-2 w-2 rounded-full", task.priority === 'urgent' ? 'bg-red-500' : 'bg-slate-300')} />
                          </div>
                          <h4 className="mt-1 text-sm font-medium text-slate-900 line-clamp-2 group-hover:text-indigo-600 dark:text-slate-200">
                             {task.title}
                          </h4>
                          <div className="mt-3 flex items-center justify-between">
                             <span className={clsx("inline-flex items-center rounded px-1.5 py-0.5 text-[10px] font-medium", 
                                task.status === 'done' ? "bg-green-100 text-green-700" : "bg-slate-200 text-slate-700 dark:bg-slate-800 dark:text-slate-400"
                             )}>
                                {t(task.status.replace('-', '_'))}
                             </span>
                             <div className="flex items-center text-[10px] text-slate-400">
                                <Calendar className="mr-1 h-3 w-3" />
                                {format(new Date(task.createdAt), 'MMM d')}
                             </div>
                          </div>
                       </div>
                    ))
                 )}
              </div>
              
              <button className="mt-4 w-full rounded-md border border-dashed border-slate-300 py-2 text-sm text-slate-500 hover:border-indigo-500 hover:text-indigo-600 dark:border-slate-700">
                 + Add Personal Task
              </button>
           </div>
        </div>
      </div>
    </div>
  );
}

