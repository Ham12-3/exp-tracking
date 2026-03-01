import { useQuery, useMutation, useQueryClient } from "@tanstack/react-query";
import { modelsApi } from "@/services/api";

export function useModels() {
  return useQuery({
    queryKey: ["models"],
    queryFn: () => modelsApi.list(),
  });
}

export function useModel(name: string) {
  return useQuery({
    queryKey: ["model", name],
    queryFn: () => modelsApi.get(name),
    enabled: !!name,
  });
}

export function useModelsByStage(stage: string) {
  return useQuery({
    queryKey: ["models", "stage", stage],
    queryFn: () => modelsApi.getByStage(stage),
    enabled: !!stage,
  });
}

export function useTransitionStage() {
  const qc = useQueryClient();
  return useMutation({
    mutationFn: modelsApi.transition,
    onSuccess: () => qc.invalidateQueries({ queryKey: ["models"] }),
  });
}
