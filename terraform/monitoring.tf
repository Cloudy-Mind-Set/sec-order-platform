resource "kubernetes_namespace" "monitoring" {
  metadata {
    name = "monitoring"
  }
}

resource "helm_release" "kube_prometheus_stack" {
  name       = "monitoring"
  repository = "https://prometheus-community.github.io/helm-charts"
  chart      = "kube-prometheus-stack"
  namespace  = kubernetes_namespace.monitoring.metadata[0].name
  version    = "~> 67.0"
  timeout    = 600

  values = [
    yamlencode({
      alertmanager = {
        enabled = false
      }
      grafana = {
        adminPassword = "admin"
        service = {
          type = "ClusterIP"
        }
      }
      prometheus = {
        prometheusSpec = {
          serviceMonitorSelectorNilUsesHelmValues = false
          retention                               = "2d"
        }
      }
    })
  ]

  depends_on = [kubernetes_namespace.monitoring]
}
