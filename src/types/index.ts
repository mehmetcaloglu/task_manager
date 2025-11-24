export type Priority = 'low' | 'medium' | 'high' | 'urgent';
export type Status = 'todo' | 'in-progress' | 'done';

export interface User {
  id: string;
  name: string;
  avatar: string;
  email: string;
}

export interface Subtask {
  id: string;
  title: string;
  completed: boolean;
}

export interface Comment {
  id: string;
  text: string;
  userId: string;
  createdAt: string;
}

export interface Activity {
  id: string;
  text: string;
  userId: string;
  createdAt: string;
}

export interface Task {
  id: string;
  title: string;
  description: string;
  status: Status;
  priority: Priority;
  assigneeId: string;
  labels: string[];
  storyPoints: number;
  subtasks: Subtask[];
  comments: Comment[];
  activities: Activity[];
  createdAt: string;
  updatedAt: string;
  projectId: string;
  sprintId?: string;
}

export interface Project {
  id: string;
  name: string;
  key: string;
  icon?: string;
}

export interface Sprint {
  id: string;
  name: string;
  startDate: string;
  endDate: string;
  status: 'active' | 'planned' | 'completed';
}

