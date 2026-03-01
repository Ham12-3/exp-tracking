import { useQuery, useMutation, useQueryClient } from "@tanstack/react-query";
import { approvalsApi } from "@/services/api";

export function usePendingApprovals() {
  return useQuery({
    queryKey: ["approvals", "pending"],
    queryFn: () => approvalsApi.getPending(),
  });
}

export function useApprovalHistory() {
  return useQuery({
    queryKey: ["approvals", "history"],
    queryFn: () => approvalsApi.getHistory(),
  });
}

export function useApproveModel() {
  const qc = useQueryClient();
  return useMutation({
    mutationFn: ({ requestId, approver, comment }: { requestId: string; approver: string; comment?: string }) =>
      approvalsApi.approve(requestId, approver, comment),
    onSuccess: () => {
      qc.invalidateQueries({ queryKey: ["approvals"] });
      qc.invalidateQueries({ queryKey: ["models"] });
    },
  });
}

export function useRejectModel() {
  const qc = useQueryClient();
  return useMutation({
    mutationFn: ({ requestId, approver, comment }: { requestId: string; approver: string; comment?: string }) =>
      approvalsApi.reject(requestId, approver, comment),
    onSuccess: () => qc.invalidateQueries({ queryKey: ["approvals"] }),
  });
}
