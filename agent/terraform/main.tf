terraform {
  required_providers {
    kubernetes = {
      source  = "hashicorp/kubernetes"
      version = "~> 2.31"
    }
  }
}

provider "kubernetes" {
  config_path = "~/.kube/config"
}

resource "kubernetes_deployment" "voice_agent" {
  metadata {
    name = "voice-agent-tf"
    labels = {
      app = "voice-agent-tf"
    }
  }

  spec {
    replicas = 1

    selector {
      match_labels = {
        app = "voice-agent-tf"
      }
    }

    template {
      metadata {
        labels = {
          app = "voice-agent-tf"
        }
      }

      spec {
        container {
          name  = "voice-agent"
          image = "waniamaqsood/devops:latest"

          port {
            container_port = 8000
          }

          readiness_probe {
            http_get {
              path = "/health"
              port = 8000
            }
            initial_delay_seconds = 15
            period_seconds        = 10
          }

          liveness_probe {
            http_get {
              path = "/health"
              port = 8000
            }
            initial_delay_seconds = 15
            period_seconds        = 15
          }
          
env {
  name = "GROQ_API_KEY"
  value_from {
    secret_key_ref {
      name = "groq-secret"
      key  = "GROQ_API_KEY"
    }
  }
}
        }
      }
    }
  }
}