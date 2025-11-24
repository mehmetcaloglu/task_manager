import { useState } from 'react';
import { useSearchParams } from 'react-router-dom';
import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query';
import { api } from '../services/api';
import { X, Share2, MoreHorizontal, Link, CheckSquare, Clock, User as UserIcon } from 'lucide-react';
import { Button, Avatar, Badge } from './ui';
import { useTranslation } from 'react-i18next';
import ReactMarkdown from 'react-markdown';
import { clsx } from 'clsx';
import { format } from 'date-fns';
import type { Task, Priority, Status, User } from '../types';

function TaskDetailContent({ task, users, onClose }: { task: Task, users: User[], onClose: () => void }) {
   const { t } = useTranslation();
   const queryClient = useQueryClient();
   const [isDescriptionEditing, setIsDescriptionEditing] = useState(false);
   const [descriptionDraft, setDescriptionDraft] = useState(task.description);

   const updateTaskMutation = useMutation({
      mutationFn: (updates: Partial<Task>) => api.updateTask(task.id, updates),
      onSuccess: () => {
         queryClient.invalidateQueries({ queryKey: ['tasks'] });
         queryClient.invalidateQueries({ queryKey: ['task', task.id] });
      },
   });

   return (
      <>
         {/* Header */}
         <div className="flex items-start justify-between px-6 py-4 border-b border-slate-100 dark:border-slate-800 bg-slate-50/50 dark:bg-slate-900/50">
            <div className="flex items-center gap-2">
               <span className="text-sm font-mono text-slate-500">#{task.id}</span>
               <div className="h-4 w-px bg-slate-300 dark:bg-slate-700 mx-2" />
               <div className="flex items-center gap-1 text-sm text-slate-500">
                  <span>Projects</span>
                  <span>/</span>
                  <span>Backend Team</span>
               </div>
            </div>
            <div className="flex items-center gap-2">
               <Button variant="ghost" size="icon"><Link className="h-4 w-4" /></Button>
               <Button variant="ghost" size="icon"><Share2 className="h-4 w-4" /></Button>
               <Button variant="ghost" size="icon"><MoreHorizontal className="h-4 w-4" /></Button>
               <Button variant="ghost" size="icon" onClick={onClose}><X className="h-5 w-5" /></Button>
            </div>
         </div>

         {/* Content */}
         <div className="flex-1 overflow-y-auto">
            <div className="flex flex-col md:flex-row h-full min-h-0">

               {/* Left Column (Main Content) */}
               <div className="flex-1 p-6 md:p-8 overflow-y-auto">
                  {/* Title */}
                  <input
                     className="w-full text-2xl font-bold bg-transparent border-0 p-0 focus:ring-0 text-slate-900 dark:text-white placeholder:text-slate-400"
                     value={task.title}
                     onChange={(e) => updateTaskMutation.mutate({ title: e.target.value })}
                  />

                  {/* Description */}
                  <div className="mt-8 group">
                     <h3 className="text-sm font-semibold text-slate-900 dark:text-slate-200 mb-2 flex items-center justify-between">
                        {t('description')}
                        {!isDescriptionEditing && (
                           <Button size="sm" variant="ghost" onClick={() => setIsDescriptionEditing(true)} className="opacity-0 group-hover:opacity-100">Edit</Button>
                        )}
                     </h3>

                     {isDescriptionEditing ? (
                        <div className="space-y-2">
                           <textarea
                              className="w-full min-h-[150px] rounded-md border border-slate-200 p-3 text-sm focus:border-indigo-500 focus:outline-none dark:bg-slate-950 dark:border-slate-800 dark:text-slate-200"
                              value={descriptionDraft}
                              onChange={(e) => setDescriptionDraft(e.target.value)}
                           />
                           <div className="flex gap-2 justify-end">
                              <Button size="sm" variant="ghost" onClick={() => setIsDescriptionEditing(false)}>Cancel</Button>
                              <Button size="sm" onClick={() => { updateTaskMutation.mutate({ description: descriptionDraft }); setIsDescriptionEditing(false); }}>Save</Button>
                           </div>
                        </div>
                     ) : (
                        <div
                           className="prose prose-sm dark:prose-invert max-w-none min-h-[60px] cursor-text rounded-md hover:bg-slate-50 dark:hover:bg-slate-800/50 p-2 -ml-2 border border-transparent hover:border-slate-200 transition-colors"
                           onClick={() => setIsDescriptionEditing(true)}
                        >
                           {task.description ? <ReactMarkdown>{task.description}</ReactMarkdown> : <span className="text-slate-400 italic">Add a description...</span>}
                        </div>
                     )}
                  </div>

                  {/* Subtasks */}
                  <div className="mt-8">
                     <h3 className="text-sm font-semibold text-slate-900 dark:text-slate-200 mb-3">{t('subtasks')}</h3>
                     <div className="space-y-2">
                        {task.subtasks?.map(st => (
                           <div key={st.id} className="flex items-center gap-3 group">
                              <input
                                 type="checkbox"
                                 checked={st.completed}
                                 className="h-4 w-4 rounded border-slate-300 text-indigo-600 focus:ring-indigo-600"
                                 readOnly
                              />
                              <span className={clsx("text-sm flex-1", st.completed && "line-through text-slate-500")}>{st.title}</span>
                              <button className="opacity-0 group-hover:opacity-100 text-slate-400 hover:text-red-500"><X className="h-4 w-4" /></button>
                           </div>
                        ))}
                        <div className="flex items-center gap-2 text-slate-500 hover:text-indigo-600 cursor-pointer text-sm py-1">
                           <CheckSquare className="h-4 w-4" />
                           <span>Add subtask</span>
                        </div>
                     </div>
                  </div>

                  {/* Activity / Comments */}
                  <div className="mt-8">
                     <h3 className="text-sm font-semibold text-slate-900 dark:text-slate-200 mb-4">{t('activity')}</h3>
                     <div className="flex gap-4">
                        <Avatar fallback="ME" className="h-8 w-8" />
                        <div className="flex-1">
                           <div className="relative">
                              <textarea
                                 className="w-full rounded-md border border-slate-200 p-3 text-sm focus:border-indigo-500 focus:outline-none focus:ring-1 focus:ring-indigo-500 dark:bg-slate-950 dark:border-slate-800 dark:text-slate-200"
                                 placeholder={t('write_comment')}
                                 rows={3}
                              />
                              <div className="absolute bottom-2 right-2">
                                 <Button size="sm">Comment</Button>
                              </div>
                           </div>
                        </div>
                     </div>

                     {/* Feed */}
                     <div className="mt-6 space-y-6">
                        <div className="flex gap-3">
                           <div className="flex h-8 w-8 items-center justify-center rounded-full bg-slate-100 dark:bg-slate-800">
                              <Clock className="h-4 w-4 text-slate-500" />
                           </div>
                           <div>
                              <p className="text-sm text-slate-600 dark:text-slate-400">
                                 <span className="font-medium text-slate-900 dark:text-slate-200">Ahmet Yılmaz</span> changed status to <span className="font-medium text-slate-900 dark:text-slate-200">In Progress</span>
                              </p>
                              <p className="text-xs text-slate-400 mt-0.5">2 hours ago</p>
                           </div>
                        </div>
                     </div>
                  </div>
               </div>

               {/* Right Column (Sidebar Metadata) */}
               <div className="w-full md:w-80 bg-slate-50 border-l border-slate-100 p-6 dark:bg-slate-950/30 dark:border-slate-800 space-y-6">

                  <div className="space-y-1">
                     <label className="text-xs font-semibold text-slate-500 uppercase tracking-wider">{t('status')}</label>
                     <select
                        value={task.status}
                        onChange={(e) => updateTaskMutation.mutate({ status: e.target.value as Status })}
                        className="w-full rounded-md border-slate-200 text-sm py-1.5 focus:border-indigo-500 focus:ring-indigo-500 dark:bg-slate-900 dark:border-slate-700"
                     >
                        <option value="todo">To Do</option>
                        <option value="in-progress">In Progress</option>
                        <option value="done">Done</option>
                     </select>
                  </div>

                  <div className="space-y-1">
                     <label className="text-xs font-semibold text-slate-500 uppercase tracking-wider">{t('assignee')}</label>
                     <div className="relative">
                        <select
                           value={task.assigneeId}
                           onChange={(e) => updateTaskMutation.mutate({ assigneeId: e.target.value })}
                           className="w-full rounded-md border-slate-200 text-sm py-1.5 pl-9 focus:border-indigo-500 focus:ring-indigo-500 dark:bg-slate-900 dark:border-slate-700 appearance-none"
                        >
                           {users.map(u => (
                              <option key={u.id} value={u.id}>{u.name}</option>
                           ))}
                        </select>
                        <UserIcon className="absolute left-2.5 top-2 h-4 w-4 text-slate-400 pointer-events-none" />
                     </div>
                  </div>

                  <div className="space-y-1">
                     <label className="text-xs font-semibold text-slate-500 uppercase tracking-wider">{t('priority')}</label>
                     <select
                        value={task.priority}
                        onChange={(e) => updateTaskMutation.mutate({ priority: e.target.value as Priority })}
                        className="w-full rounded-md border-slate-200 text-sm py-1.5 focus:border-indigo-500 focus:ring-indigo-500 dark:bg-slate-900 dark:border-slate-700"
                     >
                        <option value="low">Low</option>
                        <option value="medium">Medium</option>
                        <option value="high">High</option>
                        <option value="urgent">Urgent</option>
                     </select>
                  </div>

                  <div className="space-y-2">
                     <label className="text-xs font-semibold text-slate-500 uppercase tracking-wider">Labels</label>
                     <div className="flex flex-wrap gap-2">
                        {task.labels.map(label => (
                           <Badge key={label} variant="secondary" className="pr-1">
                              {label}
                              <button className="ml-1 hover:text-red-500"><X className="h-3 w-3" /></button>
                           </Badge>
                        ))}
                        <button className="inline-flex items-center gap-1 text-xs text-slate-500 hover:text-indigo-600">
                           <PlusIcon className="h-3 w-3" /> Add
                        </button>
                     </div>
                  </div>

                  <div className="space-y-1">
                     <label className="text-xs font-semibold text-slate-500 uppercase tracking-wider">Story Points</label>
                     <input
                        type="number"
                        value={task.storyPoints}
                        onChange={(e) => updateTaskMutation.mutate({ storyPoints: parseInt(e.target.value) || 0 })}
                        className="w-full rounded-md border-slate-200 text-sm py-1.5 focus:border-indigo-500 focus:ring-indigo-500 dark:bg-slate-900 dark:border-slate-700"
                     />
                  </div>

                  <div className="pt-4 border-t border-slate-200 dark:border-slate-800 space-y-3">
                     <div className="flex justify-between text-xs">
                        <span className="text-slate-500">Created</span>
                        <span className="text-slate-900 dark:text-slate-200">{format(new Date(task.createdAt), 'MMM d, yyyy')}</span>
                     </div>
                     <div className="flex justify-between text-xs">
                        <span className="text-slate-500">Updated</span>
                        <span className="text-slate-900 dark:text-slate-200">{format(new Date(task.updatedAt), 'MMM d, yyyy')}</span>
                     </div>
                  </div>

               </div>
            </div>
         </div>
      </>
   );
}

export function TaskDetailModal() {
  const [searchParams, setSearchParams] = useSearchParams();
  const taskId = searchParams.get('taskId');
  const isOpen = !!taskId;
  
  const { data: task, isLoading } = useQuery({
    queryKey: ['task', taskId],
    queryFn: () => api.getTask(taskId!),
    enabled: !!taskId,
  });
  
  const { data: users = [] } = useQuery({ queryKey: ['users'], queryFn: api.getUsers });

  const close = () => {
    const params = new URLSearchParams(searchParams);
    params.delete('taskId');
    setSearchParams(params);
  };

  if (!isOpen) return null;

  return (
    <div className="fixed inset-0 z-50 overflow-hidden" aria-labelledby="slide-over-title" role="dialog" aria-modal="true">
      <div className="absolute inset-0 overflow-hidden">
        {/* Backdrop */}
        <div className="absolute inset-0 bg-slate-900/50 transition-opacity backdrop-blur-sm" onClick={close}></div>
        
        <div className="pointer-events-none fixed inset-y-0 right-0 flex max-w-full pl-10 sm:pl-16">
          <div className="pointer-events-auto w-screen max-w-4xl transform transition-transform duration-500 ease-in-out bg-white dark:bg-slate-900 shadow-2xl flex flex-col h-full">
            {isLoading || !task ? (
               <div className="flex items-center justify-center h-full">
                 <div className="animate-spin rounded-full h-8 w-8 border-b-2 border-indigo-600"></div>
               </div>
            ) : (
               <TaskDetailContent task={task} users={users} onClose={close} />
            )}
          </div>
        </div>
      </div>
    </div>
  );
}

function PlusIcon({ className }: { className?: string }) {
   return (
      <svg className={className} fill="none" viewBox="0 0 24 24" stroke="currentColor">
         <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M12 4v16m8-8H4" />
      </svg>
   )
}

