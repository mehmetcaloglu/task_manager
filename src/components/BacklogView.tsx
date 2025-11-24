import { useState } from 'react';
import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query';
import { api } from '../services/api';
import type { Task, Status, Priority } from '../types';
import { useTranslation } from 'react-i18next';
import { format } from 'date-fns';
import { ChevronDown, ChevronUp, MoreHorizontal, Search, Filter } from 'lucide-react';
import { Avatar, Button } from './ui';
import { clsx } from 'clsx';
import { useNavigate } from 'react-router-dom';

type SortField = 'id' | 'title' | 'status' | 'priority' | 'assigneeId' | 'createdAt';
type SortDirection = 'asc' | 'desc';

export function BacklogView() {
  const { t } = useTranslation();
  const navigate = useNavigate();
  const queryClient = useQueryClient();
  const { data: tasks = [] } = useQuery({ queryKey: ['tasks'], queryFn: api.getTasks });
  const { data: users = [] } = useQuery({ queryKey: ['users'], queryFn: api.getUsers });

  const [sortField, setSortField] = useState<SortField>('createdAt');
  const [sortDirection, setSortDirection] = useState<SortDirection>('desc');
  const [selectedTasks, setSelectedTasks] = useState<Set<string>>(new Set());
  const [searchQuery, setSearchQuery] = useState('');

  const updateTaskMutation = useMutation({
    mutationFn: ({ id, updates }: { id: string; updates: Partial<Task> }) => api.updateTask(id, updates),
    onSuccess: () => queryClient.invalidateQueries({ queryKey: ['tasks'] }),
  });

  const handleSort = (field: SortField) => {
    if (sortField === field) {
      setSortDirection(prev => prev === 'asc' ? 'desc' : 'asc');
    } else {
      setSortField(field);
      setSortDirection('asc');
    }
  };

  const toggleSelection = (id: string) => {
    const newSelection = new Set(selectedTasks);
    if (newSelection.has(id)) newSelection.delete(id);
    else newSelection.add(id);
    setSelectedTasks(newSelection);
  };

  const toggleAll = () => {
    if (selectedTasks.size === sortedTasks.length) setSelectedTasks(new Set());
    else setSelectedTasks(new Set(sortedTasks.map(t => t.id)));
  };

  const sortedTasks = [...tasks]
    .filter(t => t.title.toLowerCase().includes(searchQuery.toLowerCase()))
    .sort((a, b) => {
      const aVal = a[sortField];
      const bVal = b[sortField];
      if (aVal < bVal) return sortDirection === 'asc' ? -1 : 1;
      if (aVal > bVal) return sortDirection === 'asc' ? 1 : -1;
      return 0;
    });

  const getStatusColor = (s: Status) => {
    switch (s) {
      case 'todo': return 'bg-slate-100 text-slate-700';
      case 'in-progress': return 'bg-blue-100 text-blue-700';
      case 'done': return 'bg-green-100 text-green-700';
    }
  };

  return (
    <div className="flex flex-col h-[calc(100vh-6rem)] gap-4">
      <div className="flex flex-col sm:flex-row items-center justify-between gap-4">
         <h1 className="text-2xl font-bold text-slate-900 dark:text-white">{t('backlog')}</h1>
         <div className="flex items-center gap-3 w-full sm:w-auto">
            <div className="relative flex-1 sm:flex-none">
               <Search className="absolute left-2.5 top-1/2 -translate-y-1/2 h-4 w-4 text-slate-400" />
               <input 
                 type="text" 
                 placeholder={t('search')} 
                 className="h-9 w-full sm:w-64 rounded-md border border-slate-200 bg-white pl-9 pr-3 text-sm focus:border-indigo-500 focus:outline-none focus:ring-1 focus:ring-indigo-500 dark:bg-slate-900 dark:border-slate-700 dark:text-slate-200"
                 value={searchQuery}
                 onChange={(e) => setSearchQuery(e.target.value)}
               />
            </div>
            <Button variant="secondary" size="sm" className="hidden sm:flex">
               <Filter className="h-4 w-4 mr-2" /> Filter
            </Button>
            <Button size="sm">
               {t('new_task')}
            </Button>
         </div>
      </div>

      <div className="flex-1 overflow-hidden rounded-lg border border-slate-200 bg-white shadow-sm dark:bg-slate-900 dark:border-slate-800 flex flex-col">
         <div className="flex items-center border-b border-slate-200 bg-slate-50 px-4 py-3 text-xs font-semibold text-slate-500 uppercase tracking-wider dark:bg-slate-900 dark:border-slate-800">
            <div className="w-10">
               <input type="checkbox" checked={selectedTasks.size === sortedTasks.length && sortedTasks.length > 0} onChange={toggleAll} className="rounded border-slate-300 text-indigo-600 focus:ring-indigo-600" />
            </div>
            <div className="w-20 cursor-pointer flex items-center gap-1 hover:text-slate-700" onClick={() => handleSort('id')}>
               ID {sortField === 'id' && (sortDirection === 'asc' ? <ChevronUp className="h-3 w-3" /> : <ChevronDown className="h-3 w-3" />)}
            </div>
            <div className="flex-1 cursor-pointer flex items-center gap-1 hover:text-slate-700" onClick={() => handleSort('title')}>
               Title {sortField === 'title' && (sortDirection === 'asc' ? <ChevronUp className="h-3 w-3" /> : <ChevronDown className="h-3 w-3" />)}
            </div>
            <div className="w-32 cursor-pointer flex items-center gap-1 hover:text-slate-700" onClick={() => handleSort('status')}>
               Status {sortField === 'status' && (sortDirection === 'asc' ? <ChevronUp className="h-3 w-3" /> : <ChevronDown className="h-3 w-3" />)}
            </div>
            <div className="w-32 cursor-pointer flex items-center gap-1 hover:text-slate-700" onClick={() => handleSort('priority')}>
               Priority {sortField === 'priority' && (sortDirection === 'asc' ? <ChevronUp className="h-3 w-3" /> : <ChevronDown className="h-3 w-3" />)}
            </div>
            <div className="w-32 cursor-pointer flex items-center gap-1 hover:text-slate-700" onClick={() => handleSort('assigneeId')}>
               Assignee {sortField === 'assigneeId' && (sortDirection === 'asc' ? <ChevronUp className="h-3 w-3" /> : <ChevronDown className="h-3 w-3" />)}
            </div>
            <div className="w-32 hidden md:flex cursor-pointer items-center gap-1 hover:text-slate-700" onClick={() => handleSort('createdAt')}>
               Created {sortField === 'createdAt' && (sortDirection === 'asc' ? <ChevronUp className="h-3 w-3" /> : <ChevronDown className="h-3 w-3" />)}
            </div>
            <div className="w-10"></div>
         </div>

         <div className="flex-1 overflow-y-auto">
            {sortedTasks.length === 0 ? (
               <div className="flex flex-col items-center justify-center h-full text-slate-500">
                  <p>No tasks found.</p>
               </div>
            ) : (
               <div className="divide-y divide-slate-100 dark:divide-slate-800">
                  {sortedTasks.map((task) => {
                     const assignee = users.find(u => u.id === task.assigneeId);
                     return (
                        <div 
                           key={task.id} 
                           className="group flex items-center px-4 py-2 hover:bg-slate-50 transition-colors dark:hover:bg-slate-800/50"
                        >
                           <div className="w-10 flex items-center">
                              <input 
                                type="checkbox" 
                                checked={selectedTasks.has(task.id)} 
                                onChange={() => toggleSelection(task.id)}
                                className="rounded border-slate-300 text-indigo-600 focus:ring-indigo-600 opacity-0 group-hover:opacity-100 transition-opacity checked:opacity-100" 
                              />
                           </div>
                           <div className="w-20 text-xs font-mono text-slate-500">#{task.id}</div>
                           <div className="flex-1 min-w-0 pr-4">
                              <div 
                                 className="text-sm font-medium text-slate-900 truncate cursor-pointer hover:text-indigo-600 dark:text-slate-200"
                                 onClick={() => navigate(`?taskId=${task.id}`)}
                              >
                                 {task.title}
                              </div>
                           </div>
                           <div className="w-32">
                              <select 
                                 value={task.status}
                                 onChange={(e) => updateTaskMutation.mutate({ id: task.id, updates: { status: e.target.value as Status } })}
                                 className={clsx("h-6 text-xs rounded-full px-2 border-0 cursor-pointer focus:ring-1 focus:ring-indigo-500", getStatusColor(task.status))}
                                 onClick={(e) => e.stopPropagation()}
                              >
                                 <option value="todo">To Do</option>
                                 <option value="in-progress">In Progress</option>
                                 <option value="done">Done</option>
                              </select>
                           </div>
                           <div className="w-32">
                              <select 
                                 value={task.priority}
                                 onChange={(e) => updateTaskMutation.mutate({ id: task.id, updates: { priority: e.target.value as Priority } })}
                                 className={clsx("h-6 text-xs rounded border border-transparent px-1 cursor-pointer focus:ring-1 focus:ring-indigo-500 bg-transparent", 
                                    task.priority === 'urgent' && "text-red-600 font-medium",
                                    task.priority === 'high' && "text-orange-600",
                                    task.priority === 'medium' && "text-blue-600",
                                    task.priority === 'low' && "text-slate-500"
                                 )}
                                 onClick={(e) => e.stopPropagation()}
                              >
                                 <option value="low">Low</option>
                                 <option value="medium">Medium</option>
                                 <option value="high">High</option>
                                 <option value="urgent">Urgent</option>
                              </select>
                           </div>
                           <div className="w-32 flex items-center">
                              {assignee ? (
                                 <div className="flex items-center gap-2">
                                    <Avatar src={assignee.avatar} fallback={assignee.name.substring(0, 2)} className="h-6 w-6" />
                                    <span className="text-xs text-slate-600 truncate max-w-[80px] dark:text-slate-400">{assignee.name}</span>
                                 </div>
                              ) : (
                                 <span className="text-xs text-slate-400">Unassigned</span>
                              )}
                           </div>
                           <div className="w-32 hidden md:block text-xs text-slate-500">
                              {format(new Date(task.createdAt), 'MMM d, yyyy')}
                           </div>
                           <div className="w-10 flex justify-end">
                              <button className="text-slate-400 hover:text-slate-600 opacity-0 group-hover:opacity-100 transition-opacity">
                                 <MoreHorizontal className="h-4 w-4" />
                              </button>
                           </div>
                        </div>
                     );
                  })}
               </div>
            )}
         </div>
         
         <div className="border-t border-slate-200 bg-slate-50 px-4 py-2 flex items-center justify-between text-xs text-slate-500 dark:bg-slate-900 dark:border-slate-800">
            <span>{sortedTasks.length} tasks</span>
            <div className="flex gap-2">
               <button disabled className="disabled:opacity-50">Previous</button>
               <button disabled className="disabled:opacity-50">Next</button>
            </div>
         </div>
      </div>
    </div>
  );
}

