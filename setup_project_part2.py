import os

PROJECT_DIR = "jules-task-manager"

files = {
    "src/components/ui/index.tsx": """import React from 'react';
import { clsx, type ClassValue } from 'clsx';
import { twMerge } from 'tailwind-merge';

export function cn(...inputs: ClassValue[]) {
  return twMerge(clsx(inputs));
}

export const Button = React.forwardRef<HTMLButtonElement, React.ButtonHTMLAttributes<HTMLButtonElement> & { variant?: 'primary' | 'secondary' | 'ghost' | 'danger', size?: 'sm' | 'md' | 'lg' | 'icon' }>(
  ({ className, variant = 'primary', size = 'md', ...props }, ref) => {
    const variants = {
      primary: 'bg-indigo-600 text-white hover:bg-indigo-700 shadow-sm',
      secondary: 'bg-white text-slate-700 border border-slate-200 hover:bg-slate-50 shadow-sm',
      ghost: 'bg-transparent text-slate-600 hover:bg-slate-100',
      danger: 'bg-red-50 text-red-600 hover:bg-red-100',
    };
    
    const sizes = {
      sm: 'h-8 px-3 text-xs',
      md: 'h-10 px-4 py-2 text-sm',
      lg: 'h-12 px-6 text-base',
      icon: 'h-9 w-9 p-0 flex items-center justify-center',
    };

    return (
      <button
        ref={ref}
        className={cn(
          'inline-flex items-center justify-center rounded-md font-medium transition-colors focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-indigo-500 disabled:pointer-events-none disabled:opacity-50',
          variants[variant],
          sizes[size],
          className
        )}
        {...props}
      />
    );
  }
);
Button.displayName = 'Button';

export const Input = React.forwardRef<HTMLInputElement, React.InputHTMLAttributes<HTMLInputElement>>(
  ({ className, ...props }, ref) => {
    return (
      <input
        ref={ref}
        className={cn(
          'flex h-9 w-full rounded-md border border-slate-200 bg-white px-3 py-1 text-sm shadow-sm transition-colors file:border-0 file:bg-transparent file:text-sm file:font-medium placeholder:text-slate-400 focus-visible:outline-none focus-visible:ring-1 focus-visible:ring-indigo-500 disabled:cursor-not-allowed disabled:opacity-50 dark:border-slate-800 dark:bg-slate-950 dark:placeholder:text-slate-400',
          className
        )}
        {...props}
      />
    );
  }
);
Input.displayName = 'Input';

export function Avatar({ src, alt, fallback, className }: { src?: string; alt?: string; fallback: string; className?: string }) {
  return (
    <div className={cn("relative flex h-8 w-8 shrink-0 overflow-hidden rounded-full", className)}>
      {src ? (
        <img className="aspect-square h-full w-full object-cover" src={src} alt={alt} />
      ) : (
        <div className="flex h-full w-full items-center justify-center rounded-full bg-slate-100 text-xs font-medium text-slate-600">
          {fallback}
        </div>
      )}
    </div>
  );
}

export function Badge({ children, variant = 'default', className }: { children: React.ReactNode, variant?: 'default' | 'outline' | 'secondary' | 'danger' | 'success', className?: string }) {
  const variants = {
    default: 'border-transparent bg-indigo-600 text-white hover:bg-indigo-700',
    secondary: 'border-transparent bg-slate-100 text-slate-900 hover:bg-slate-200',
    outline: 'text-slate-900 border-slate-200 hover:bg-slate-100',
    danger: 'border-transparent bg-red-100 text-red-700',
    success: 'border-transparent bg-green-100 text-green-700',
  };

  return (
    <div className={cn("inline-flex items-center rounded-full border px-2.5 py-0.5 text-xs font-semibold transition-colors focus:outline-none focus:ring-2 focus:ring-slate-400 focus:ring-offset-2", variants[variant], className)}>
      {children}
    </div>
  );
}

export function Skeleton({ className, ...props }: React.HTMLAttributes<HTMLDivElement>) {
  return (
    <div
      className={cn("animate-pulse rounded-md bg-slate-200 dark:bg-slate-800", className)}
      {...props}
    />
  );
}""",

    "src/components/ui/ToastNotification.tsx": """import React, { createContext, useContext, useState, useCallback } from 'react';
import { X, CheckCircle, AlertCircle, Info } from 'lucide-react';
import { cn } from './index';

type ToastType = 'success' | 'error' | 'info';

interface Toast {
  id: string;
  message: string;
  type: ToastType;
}

interface ToastContextType {
  addToast: (message: string, type: ToastType) => void;
  removeToast: (id: string) => void;
}

const ToastContext = createContext<ToastContextType | undefined>(undefined);

export function ToastProvider({ children }: { children: React.ReactNode }) {
  const [toasts, setToasts] = useState<Toast[]>([]);

  const addToast = useCallback((message: string, type: ToastType) => {
    const id = Math.random().toString(36).substr(2, 9);
    setToasts((prev) => [...prev, { id, message, type }]);
    setTimeout(() => {
      setToasts((prev) => prev.filter((t) => t.id !== id));
    }, 3000);
  }, []);

  const removeToast = useCallback((id: string) => {
    setToasts((prev) => prev.filter((t) => t.id !== id));
  }, []);

  return (
    <ToastContext.Provider value={{ addToast, removeToast }}>
      {children}
      <div className="fixed top-4 right-4 z-50 flex flex-col gap-2">
        {toasts.map((toast) => (
          <div
            key={toast.id}
            className={cn(
              "flex items-center gap-3 rounded-lg px-4 py-3 shadow-lg transition-all min-w-[300px]",
              toast.type === 'success' && "bg-green-50 text-green-900 border border-green-200",
              toast.type === 'error' && "bg-red-50 text-red-900 border border-red-200",
              toast.type === 'info' && "bg-blue-50 text-blue-900 border border-blue-200"
            )}
          >
            {toast.type === 'success' && <CheckCircle className="h-5 w-5 text-green-600" />}
            {toast.type === 'error' && <AlertCircle className="h-5 w-5 text-red-600" />}
            {toast.type === 'info' && <Info className="h-5 w-5 text-blue-600" />}
            <span className="text-sm font-medium flex-1">{toast.message}</span>
            <button onClick={() => removeToast(toast.id)} className="text-slate-500 hover:text-slate-800">
              <X className="h-4 w-4" />
            </button>
          </div>
        ))}
      </div>
    </ToastContext.Provider>
  );
}

export const useToast = () => {
  const context = useContext(ToastContext);
  if (!context) throw new Error('useToast must be used within a ToastProvider');
  return context;
};""",

    "src/components/CommandPalette.tsx": """import { useEffect, useState, useRef } from 'react';
import { useNavigate } from 'react-router-dom';
import { Search, Command, Check } from 'lucide-react';
import { useTranslation } from 'react-i18next';
import { useAppStore } from '../store/useAppStore';

const STATIC_COMMANDS = [
  { id: 'home', label: 'Go to Dashboard', action: '/' },
  { id: 'board', label: 'Go to Active Sprint', action: '/board' },
  { id: 'backlog', label: 'Go to Backlog', action: '/backlog' },
  { id: 'issues', label: 'Go to Issues', action: '/issues' },
  { id: 'theme-light', label: 'Theme: Light', action: 'theme:light' },
  { id: 'theme-dark', label: 'Theme: Dark', action: 'theme:dark' },
];

export function CommandPalette() {
  const [isOpen, setIsOpen] = useState(false);
  const [query, setQuery] = useState('');
  const navigate = useNavigate();
  const { t } = useTranslation();
  const { setTheme } = useAppStore();
  const inputRef = useRef<HTMLInputElement>(null);

  useEffect(() => {
    const handleKeyDown = (e: KeyboardEvent) => {
      if (e.key === 'k' && (e.metaKey || e.ctrlKey)) {
        e.preventDefault();
        setIsOpen((prev) => !prev);
      }
      if (e.key === 'Escape') {
        setIsOpen(false);
      }
    };
    window.addEventListener('keydown', handleKeyDown);
    return () => window.removeEventListener('keydown', handleKeyDown);
  }, []);

  useEffect(() => {
    if (isOpen) {
      setTimeout(() => inputRef.current?.focus(), 100);
    }
  }, [isOpen]);

  const filteredCommands = STATIC_COMMANDS.filter(cmd => 
    cmd.label.toLowerCase().includes(query.toLowerCase())
  );

  const executeCommand = (cmd: typeof STATIC_COMMANDS[0]) => {
    if (cmd.action.startsWith('theme:')) {
      setTheme(cmd.action.split(':')[1] as 'light' | 'dark');
    } else {
      navigate(cmd.action);
    }
    setIsOpen(false);
    setQuery('');
  };

  if (!isOpen) return null;

  return (
    <div className="fixed inset-0 z-50 flex items-start justify-center pt-[20vh] bg-black/50 backdrop-blur-sm">
      <div className="w-full max-w-lg overflow-hidden rounded-xl bg-white shadow-2xl ring-1 ring-slate-200 dark:bg-slate-900 dark:ring-slate-800 animate-in fade-in zoom-in-95 duration-100">
        <div className="flex items-center border-b border-slate-100 px-3 dark:border-slate-800">
          <Search className="h-5 w-5 text-slate-400" />
          <input
            ref={inputRef}
            className="flex-1 border-0 bg-transparent px-3 py-4 text-base placeholder:text-slate-400 focus:outline-none dark:text-slate-100"
            placeholder={t('search')}
            value={query}
            onChange={(e) => setQuery(e.target.value)}
          />
          <kbd className="pointer-events-none inline-flex h-5 select-none items-center gap-1 rounded border border-slate-200 bg-slate-50 px-1.5 font-mono text-[10px] font-medium text-slate-500 dark:border-slate-700 dark:bg-slate-800">
            <span className="text-xs">ESC</span>
          </kbd>
        </div>
        <div className="max-h-96 overflow-y-auto p-2">
          {filteredCommands.length === 0 ? (
            <div className="py-6 text-center text-sm text-slate-500">No results found.</div>
          ) : (
            <div className="space-y-1">
              {filteredCommands.map((cmd) => (
                <button
                  key={cmd.id}
                  onClick={() => executeCommand(cmd)}
                  className="flex w-full items-center gap-3 rounded-md px-3 py-2 text-left text-sm text-slate-700 hover:bg-slate-100 hover:text-indigo-600 dark:text-slate-300 dark:hover:bg-slate-800 dark:hover:text-indigo-400"
                >
                  {cmd.id.startsWith('theme') ? <Check className="h-4 w-4" /> : <Command className="h-4 w-4" />}
                  {cmd.label}
                </button>
              ))}
            </div>
          )}
        </div>
      </div>
    </div>
  );
}""",

    "src/components/TaskDetailModal.tsx": """import { useState } from 'react';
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
                     <h3 className="text-sm font-semibold text-slate-900 dark:text-slate-200 mb-2 flex items
