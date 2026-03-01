import { useQuery, useMutation, useQueryClient } from "@tanstack/react-query";
import { experimentsApi } from "@/services/api";

export function useExperiments(limit = 100, offset = 0) {
  return useQuery({
    queryKey: ["experiments", limit, offset],
    queryFn: () => experimentsApi.list(limit, offset),
  });
}

export function useExperiment(id: string) {
  return useQuery({
    queryKey: ["experiment", id],
    queryFn: () => experimentsApi.get(id),
    enabled: !!id,
  });
}

export function useExperimentRuns(experimentId: string) {
  return useQuery({
    queryKey: ["runs", experimentId],
    queryFn: () => experimentsApi.listRuns(experimentId),
    enabled: !!experimentId,
  });
}

export function useCreateExperiment() {
  const qc = useQueryClient();
  return useMutation({
    mutationFn: experimentsApi.create,
    onSuccess: () => qc.invalidateQueries({ queryKey: ["experiments"] }),
  });
}

export function useDeleteExperiment() {
  const qc = useQueryClient();
  return useMutation({
    mutationFn: experimentsApi.delete,
    onSuccess: () => qc.invalidateQueries({ queryKey: ["experiments"] }),
  });
}
