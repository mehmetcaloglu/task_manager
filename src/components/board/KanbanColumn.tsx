import React, { useState } from 'react';
import { SortableContext, verticalListSortingStrategy } from '@dnd-kit/sortable';
import { useDroppable } from '@dnd-kit/core';
import type { Task, Status, User } from '../../types';
import { TaskCard } from './TaskCard';
import { Plus } from 'lucide-react';
import { cn } from '../ui';
import { useTranslation } from 'react-i18next';

interface ColumnProps {
  id: Status;
  title: string;
  tasks: Task[];
  users: User[];
  onAddTask: (title: string, status: Status) => void;
}

export function KanbanColumn({ id, title, tasks, users, onAddTask }: ColumnProps) {
  const { setNodeRef } = useDroppable({ id });
  const { t } = useTranslation();
  
  const [isAdding, setIsAdding] = useState(false);
  const [newTaskTitle, setNewTaskTitle] = useState('');

  const handleKeyDown = (e: React.KeyboardEvent) => {
    if (e.key === 'Enter' && newTaskTitle.trim()) {
      onAddTask(newTaskTitle, id);
      setNewTaskTitle('');
    } else if (e.key === 'Escape') {
      setIsAdding(false);
    }
  };

  const getStatusColor = (s: Status) => {
    switch (s) {
      case 'todo': return 'border-l-slate-400';
      case 'in-progress': return 'border-l-blue-500';
      case 'done': return 'border-l-green-500';
      default: return 'border-l-slate-400';
    }
  };

  return (
    <div className="flex flex-col h-full min-w-[300px] w-[350px] rounded-xl bg-slate-50/50 border border-slate-200/60 dark:bg-slate-900/50 dark:border-slate-800">
      <div className={cn("flex items-center justify-between p-4 border-b border-slate-100 dark:border-slate-800 border-l-4", getStatusColor(id))}>
        <div className="flex items-center gap-2">
           <h3 className="font-semibold text-slate-700 dark:text-slate-200">{title}</h3>
           <span className="flex items-center justify-center rounded-full bg-slate-200 px-2 py-0.5 text-xs font-medium text-slate-600 dark:bg-slate-800 dark:text-slate-400">
             {tasks.length}
           </span>
        </div>
        <div className="flex gap-1">
          <button onClick={() => setIsAdding(true)} className="p-1 rounded hover:bg-slate-200 dark:hover:bg-slate-800 text-slate-500">
             <Plus className="h-4 w-4" />
          </button>
        </div>
      </div>

      <div ref={setNodeRef} className="flex-1 overflow-y-auto p-3 flex flex-col gap-3 min-h-[100px]">
        <SortableContext items={tasks.map(t => t.id)} strategy={verticalListSortingStrategy}>
          {tasks.map((task) => {
            const user = users.find((u) => u.id === task.assigneeId);
            return <TaskCard key={task.id} task={task} userAvatar={user?.avatar} />;
          })}
        </SortableContext>
        
        {isAdding ? (
          <div className="rounded-lg border border-indigo-200 bg-white p-2 shadow-sm dark:bg-slate-900 dark:border-slate-700 animate-in fade-in slide-in-from-top-2">
            <textarea
              autoFocus
              className="w-full resize-none bg-transparent text-sm focus:outline-none dark:text-slate-200"
              placeholder={t('new_task') + "..."}
              rows={2}
              value={newTaskTitle}
              onChange={(e) => setNewTaskTitle(e.target.value)}
              onKeyDown={handleKeyDown}
              onBlur={() => !newTaskTitle && setIsAdding(false)}
            />
            <div className="flex justify-end gap-2 mt-2">
               <button onClick={() => setIsAdding(false)} className="text-xs text-slate-500 hover:text-slate-700">Cancel</button>
               <button 
                 onClick={() => { if(newTaskTitle.trim()) { onAddTask(newTaskTitle, id); setNewTaskTitle(''); }}}
                 className="text-xs font-medium text-indigo-600 hover:text-indigo-700"
               >
                 Add
               </button>
            </div>
          </div>
        ) : (
           <button 
             onClick={() => setIsAdding(true)}
             className="flex items-center gap-2 rounded-lg p-2 text-sm text-slate-500 hover:bg-slate-100 dark:hover:bg-slate-800 transition-colors"
           >
             <Plus className="h-4 w-4" />
             <span>{t('new_task')}</span>
           </button>
        )}
      </div>
    </div>
  );
}

