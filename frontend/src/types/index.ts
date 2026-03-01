export type Stage = "Development" | "Staging" | "Production" | "Archived";
export type RunStatus = "RUNNING" | "FINISHED" | "FAILED" | "KILLED";
export type ApprovalStatus = "pending" | "approved" | "rejected";

export interface Experiment {
  experiment_id: string;
  name: string;
  lifecycle_stage: string;
  tags: Record<string, string>;
}

export interface Run {
  run_id: string;
  experiment_id: string;
  status: RunStatus;
  start_time?: number;
  end_time?: number;
  metrics: Record<string, number>;
  params: Record<string, string>;
  tags: Record<string, string>;
}

export interface Metric {
  key: string;
  value: number;
  step: number;
  timestamp: number;
}

export interface Model {
  name: string;
  description: string;
  framework: string;
  tags: Record<string, string>;
  versions: ModelVersion[];
}

export interface ModelVersion {
  version: string;
  stage: Stage;
  source?: string;
  status: string;
  metrics: Record<string, number>;
  description?: string;
}

export interface ApprovalRequest {
  id: string;
  model_name: string;
  version: string;
  from_stage: string;
  to_stage: string;
  requester: string;
  status: ApprovalStatus;
  metrics: Record<string, number>;
  comparison_notes: string;
  auto_eligible?: boolean;
  created_at: string;
}

export interface ApprovalDecision {
  model_name: string;
  version: string;
  transition: string;
  status: string;
  decided_by: string;
  date: string;
}

export interface TeamMember {
  name: string;
  email: string;
  role: string;
  avatar_color: string;
}

export interface ConnectionSettings {
  tracking_uri: string;
  artifact_store: string;
  backend_store: string;
  default_experiment: string;
}

export interface NotificationPreferences {
  approval_requests: boolean;
  experiment_completion: boolean;
  model_stage_changes: boolean;
  weekly_summary: boolean;
}

export interface Activity {
  type: string;
  message: string;
  time: string;
  status: "success" | "info" | "warning" | "error";
}

export interface DashboardStats {
  total_experiments: number;
  active_models: number;
  pending_approvals: number;
  avg_accuracy: number;
  recent_activity: Activity[];
}

export interface PaginatedResponse<T> {
  items: T[];
  total: number;
  offset: number;
  limit: number;
}
