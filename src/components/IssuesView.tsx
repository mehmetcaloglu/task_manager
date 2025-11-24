import { useState } from 'react';
import { useQuery } from '@tanstack/react-query';
import { api } from '../services/api';
import { Search, Filter, SlidersHorizontal, AlertCircle, CheckCircle2, Circle } from 'lucide-react';
import { useTranslation } from 'react-i18next';
import { Button, Badge, Avatar } from './ui';
import { clsx } from 'clsx';
import { format } from 'date-fns';
import { useNavigate } from 'react-router-dom';

export function IssuesView() {
  const { t } = useTranslation();
  const navigate = useNavigate();
  const { data: tasks = [] } = useQuery({ queryKey: ['tasks'], queryFn: api.getTasks });
  const { data: users = [] } = useQuery({ queryKey: ['users'], queryFn: api.getUsers });

  const [search, setSearch] = useState('');
  const [selectedStatus, setSelectedStatus] = useState<string[]>([]);
  const [selectedPriority, setSelectedPriority] = useState<string[]>([]);

  const filteredTasks = tasks.filter(task => {
    const matchesSearch = task.title.toLowerCase().includes(search.toLowerCase()) || task.id.includes(search);
    const matchesStatus = selectedStatus.length === 0 || selectedStatus.includes(task.status);
    const matchesPriority = selectedPriority.length === 0 || selectedPriority.includes(task.priority);
    return matchesSearch && matchesStatus && matchesPriority;
  });

  const toggleFilter = (setFn: React.Dispatch<React.SetStateAction<string[]>>, current: string[], value: string) => {
    if (current.includes(value)) {
      setFn(current.filter(i => i !== value));
    } else {
      setFn([...current, value]);
    }
  };

  return (
    <div className="flex h-[calc(100vh-6rem)] gap-6">
      <div className="w-64 shrink-0 overflow-y-auto hidden md:block border-r border-slate-200 dark:border-slate-800 pr-6">
        <div className="space-y-6">
           <div>
              <h3 className="text-sm font-semibold text-slate-900 dark:text-slate-200 mb-3">Status</h3>
              <div className="space-y-2">
                 {['todo', 'in-progress', 'done'].map(status => (
                    <label key={status} className="flex items-center gap-2 cursor-pointer group">
                       <input 
                         type="checkbox" 
                         className="rounded border-slate-300 text-indigo-600 focus:ring-indigo-600"
                         checked={selectedStatus.includes(status)}
                         onChange={() => toggleFilter(setSelectedStatus, selectedStatus, status)}
                       />
                       <span className="text-sm text-slate-600 group-hover:text-slate-900 dark:text-slate-400 dark:group-hover:text-slate-200 capitalize">
                          {status.replace('-', ' ')}
                       </span>
                       <span className="ml-auto text-xs text-slate-400">
                          {tasks.filter(t => t.status === status).length}
                       </span>
                    </label>
                 ))}
              </div>
           </div>

           <div>
              <h3 className="text-sm font-semibold text-slate-900 dark:text-slate-200 mb-3">Priority</h3>
              <div className="space-y-2">
                 {['urgent', 'high', 'medium', 'low'].map(p => (
                    <label key={p} className="flex items-center gap-2 cursor-pointer group">
                       <input 
                         type="checkbox" 
                         className="rounded border-slate-300 text-indigo-600 focus:ring-indigo-600"
                         checked={selectedPriority.includes(p)}
                         onChange={() => toggleFilter(setSelectedPriority, selectedPriority, p)}
                       />
                       <span className={clsx("h-2 w-2 rounded-full", 
                          p === 'urgent' ? 'bg-red-500' : 
                          p === 'high' ? 'bg-orange-500' :
                          p === 'medium' ? 'bg-blue-500' : 'bg-slate-400'
                       )} />
                       <span className="text-sm text-slate-600 group-hover:text-slate-900 dark:text-slate-400 dark:group-hover:text-slate-200 capitalize">
                          {p}
                       </span>
                    </label>
                 ))}
              </div>
           </div>
        </div>
      </div>

      <div className="flex-1 flex flex-col min-w-0">
         <div className="flex items-center justify-between gap-4 mb-4">
            <h1 className="text-2xl font-bold text-slate-900 dark:text-white">{t('issues')}</h1>
            <div className="flex items-center gap-2">
               <div className="relative">
                  <Search className="absolute left-2.5 top-1/2 -translate-y-1/2 h-4 w-4 text-slate-400" />
                  <input 
                    type="text" 
                    placeholder="Search issues..." 
                    className="h-9 w-64 rounded-md border border-slate-200 bg-white pl-9 pr-3 text-sm focus:border-indigo-500 focus:outline-none focus:ring-1 focus:ring-indigo-500 dark:bg-slate-900 dark:border-slate-700 dark:text-slate-200"
                    value={search}
                    onChange={(e) => setSearch(e.target.value)}
                  />
               </div>
               <Button variant="secondary" size="icon" className="md:hidden">
                  <Filter className="h-4 w-4" />
               </Button>
               <Button>
                  New Issue
               </Button>
            </div>
         </div>

         <div className="flex-1 overflow-y-auto rounded-lg border border-slate-200 bg-white shadow-sm dark:bg-slate-900 dark:border-slate-800">
            {filteredTasks.length === 0 ? (
               <div className="flex flex-col items-center justify-center h-full text-slate-500 p-8">
                  <AlertCircle className="h-10 w-10 mb-4 text-slate-300" />
                  <p className="text-lg font-medium">No issues found</p>
                  <p className="text-sm">Try adjusting your filters or search query.</p>
               </div>
            ) : (
               <div className="divide-y divide-slate-100 dark:divide-slate-800">
                  {filteredTasks.map(task => {
                     const assignee = users.find(u => u.id === task.assigneeId);
                     const Icon = task.status === 'done' ? CheckCircle2 : task.status === 'in-progress' ? Circle : Circle;
                     
                     return (
                        <div 
                           key={task.id} 
                           onClick={() => navigate(`?taskId=${task.id}`)}
                           className="group flex gap-4 p-4 hover:bg-slate-50 cursor-pointer dark:hover:bg-slate-800/50"
                        >
                           <div className="pt-1">
                              <Icon className={clsx("h-5 w-5", 
                                 task.status === 'done' ? "text-green-500" : 
                                 task.status === 'in-progress' ? "text-blue-500" : "text-slate-400"
                              )} />
                           </div>
                           <div className="flex-1 min-w-0">
                              <div className="flex items-center gap-2 mb-1">
                                 <span className="text-sm font-medium text-slate-900 dark:text-slate-200 group-hover:text-indigo-600">
                                    {task.title}
                                 </span>
                                 {task.labels.map(l => (
                                    <Badge key={l} variant="secondary" className="px-1.5 py-0 text-[10px] uppercase">{l}</Badge>
                                 ))}
                              </div>
                              <div className="flex items-center gap-4 text-xs text-slate-500">
                                 <span className="font-mono text-slate-400">#{task.id}</span>
                                 <span>Opened {format(new Date(task.createdAt), 'MMM d')} by <span className="text-slate-700 dark:text-slate-300">Ahmet Yılmaz</span></span>
                                 {assignee && (
                                    <span className="flex items-center gap-1">
                                       <Avatar src={assignee.avatar} fallback="U" className="h-4 w-4" />
                                       <span>{assignee.name}</span>
                                    </span>
                                 )}
                              </div>
                           </div>
                           <div className="text-right pl-4">
                              <div className="flex items-center justify-end gap-1 mb-1">
                                 {task.priority === 'urgent' && <Badge variant="danger">Urgent</Badge>}
                                 {task.priority === 'high' && <Badge variant="secondary" className="bg-orange-100 text-orange-700">High</Badge>}
                              </div>
                              <div className="text-xs text-slate-400 flex items-center justify-end gap-1">
                                 <SlidersHorizontal className="h-3 w-3" />
                                 {task.storyPoints}
                              </div>
                           </div>
                        </div>
                     );
                  })}
               </div>
            )}
         </div>
      </div>
    </div>
  );
}

