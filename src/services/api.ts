import type { Task, User, Project, Sprint } from '../types';
import { TASKS, USERS, PROJECTS, SPRINTS } from './mockData';

const DELAY = 500;

const delay = (ms: number) => new Promise((resolve) => setTimeout(resolve, ms));

let tasks = [...TASKS];
const users = [...USERS];
const projects = [...PROJECTS];
const sprints = [...SPRINTS];

export const api = {
  getTasks: async (): Promise<Task[]> => {
    await delay(DELAY);
    return tasks;
  },

  getTask: async (id: string): Promise<Task | undefined> => {
    await delay(DELAY);
    return tasks.find((t) => t.id === id);
  },

  createTask: async (task: Partial<Task>): Promise<Task> => {
    await delay(DELAY);
    const newTask: Task = {
      id: Math.random().toString(36).substr(2, 9),
      title: task.title || 'New Task',
      status: task.status || 'todo',
      priority: task.priority || 'medium',
      assigneeId: task.assigneeId || 'u1',
      labels: task.labels || [],
      description: task.description || '',
      storyPoints: task.storyPoints || 0,
      projectId: task.projectId || 'p1',
      subtasks: task.subtasks || [],
      comments: task.comments || [],
      activities: task.activities || [],
      createdAt: new Date().toISOString(),
      updatedAt: new Date().toISOString(),
      ...task
    } as Task;
    tasks.push(newTask);
    return newTask;
  },

  updateTask: async (id: string, updates: Partial<Task>): Promise<Task> => {
    await delay(DELAY);
    const index = tasks.findIndex((t) => t.id === id);
    if (index === -1) throw new Error('Task not found');
    
    tasks[index] = { ...tasks[index], ...updates, updatedAt: new Date().toISOString() };
    return tasks[index];
  },

  deleteTask: async (id: string): Promise<void> => {
    await delay(DELAY);
    tasks = tasks.filter((t) => t.id !== id);
  },

  getUsers: async (): Promise<User[]> => {
    await delay(DELAY);
    return users;
  },

  getProjects: async (): Promise<Project[]> => {
    await delay(DELAY);
    return projects;
  },

  getSprints: async (): Promise<Sprint[]> => {
    await delay(DELAY);
    return sprints;
  }
};

