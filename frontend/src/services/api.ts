import axios from "axios";
import type {
  Experiment,
  Run,
  Model,
  ApprovalRequest,
  ApprovalDecision,
  ConnectionSettings,
  NotificationPreferences,
  TeamMember,
  DashboardStats,
} from "@/types";

const api = axios.create({
  baseURL: "/api",
  headers: { "Content-Type": "application/json" },
});

// --- Experiments ---
export const experimentsApi = {
  list: (limit = 100, offset = 0) =>
    api.get<{ experiments: Experiment[]; total: number }>("/experiments", { params: { limit, offset } }).then((r) => r.data),

  get: (id: string) => api.get<Experiment>(`/experiments/${id}`).then((r) => r.data),

  create: (data: { name: string; tags?: Record<string, string> }) =>
    api.post<Experiment>("/experiments", data).then((r) => r.data),

  delete: (id: string) => api.delete(`/experiments/${id}`).then((r) => r.data),

  listRuns: (experimentId: string) =>
    api.get<{ runs: Run[]; total: number }>(`/experiments/${experimentId}/runs`).then((r) => r.data),

  search: (filter: string, maxResults = 100) =>
    api.post<{ experiments: Experiment[]; total: number }>("/experiments/search", { filter_string: filter, max_results: maxResults }).then((r) => r.data),
};

// --- Models ---
export const modelsApi = {
  list: () => api.get<{ models: Model[]; total: number }>("/models").then((r) => r.data),

  get: (name: string) => api.get<Model>(`/models/${name}`).then((r) => r.data),

  register: (data: { name: string; version: string; framework?: string }) =>
    api.post<Model>("/models", data).then((r) => r.data),

  delete: (name: string) => api.delete(`/models/${name}`).then((r) => r.data),

  getByStage: (stage: string) =>
    api.get<{ models: Model[]; total: number }>(`/models/stages/${stage}`).then((r) => r.data),

  transition: (data: { model_name: string; version: string; to_stage: string }) =>
    api.post("/models/transition", data).then((r) => r.data),

  compare: (data: { model_a: string; version_a: string; model_b: string; version_b: string }) =>
    api.post("/models/compare", data).then((r) => r.data),
};

// --- Approvals ---
export const approvalsApi = {
  getPending: () =>
    api.get<{ approvals: ApprovalRequest[]; total: number }>("/models/approvals/pending").then((r) => r.data),

  getHistory: () =>
    api.get<{ decisions: ApprovalDecision[] }>("/models/approvals/history").then((r) => r.data),

  approve: (requestId: string, approver: string, comment = "") =>
    api.post("/models/approvals/approve", { request_id: requestId, approver, comment }).then((r) => r.data),

  reject: (requestId: string, approver: string, comment = "") =>
    api.post("/models/approvals/reject", { request_id: requestId, approver, comment }).then((r) => r.data),
};

// --- Settings ---
export const settingsApi = {
  getConnection: () => api.get<ConnectionSettings>("/settings/connection").then((r) => r.data),
  updateConnection: (data: ConnectionSettings) => api.put("/settings/connection", data).then((r) => r.data),
  testConnection: () => api.post<{ status: string; message: string }>("/settings/connection/test").then((r) => r.data),

  getNotifications: () => api.get<NotificationPreferences>("/settings/notifications").then((r) => r.data),
  updateNotifications: (data: NotificationPreferences) => api.put("/settings/notifications", data).then((r) => r.data),

  getTeam: () => api.get<{ members: TeamMember[]; total: number }>("/settings/team").then((r) => r.data),
  inviteMember: (data: { name: string; email: string; role: string }) => api.post("/settings/team", data).then((r) => r.data),
};

// --- Dashboard ---
export const dashboardApi = {
  getStats: () => api.get<DashboardStats>("/dashboard/stats").then((r) => r.data),
};
