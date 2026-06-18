# Déploiement Kubernetes (Doc fait par Claude)

## Description
Ce dossier contient l'évolution complète du déploiement Kubernetes de l'image Docker `registry.cluster.wik.cloud/public/echo` sur minikube :
- **Pod** : Déploiement d'un seul Pod
- **ReplicaSet** : Déploiement de 4 réplicas du Pod
- **Deployment** : Gestion avec stratégie de mise à jour RollingUpdate
- **Service** : Exposition du Deployment
- **Ingress** : Exposition HTTP via nginx

## Fichiers YAML

- **k8s/pod.yaml** : Configuration d'un Pod Kubernetes
- **k8s/replicaset.yaml** : ReplicaSet déployant 4 réplicas du Pod
- **k8s/deployment.yaml** : Deployment avec stratégie RollingUpdate (50% maxUnavailable)
- **k8s/service.yaml** : Service ClusterIP pour exposer les Pods du Deployment
- **k8s/ingress.yaml** : Ingress nginx pour accès HTTP

## Prérequis

- minikube installé et démarré
- kubectl installé et configuré pour accéder au cluster minikube

## Instructions de déploiement

### Option 1 : Déployer avec un Pod simple

```bash
kubectl apply -f k8s/pod.yaml
kubectl get pods
kubectl describe pod echo-pod
```

### Option 2 : Déployer avec un ReplicaSet (4 réplicas)

```bash
# Supprimer le Pod précédent si nécessaire
kubectl delete pod echo-pod

# Déployer le ReplicaSet
kubectl apply -f k8s/replicaset.yaml

# Vérifier les réplicas
kubectl get replicasets
kubectl get pods -l app=echo
```

### Option 3 : Déployer avec un Deployment

```bash
# Supprimer le ReplicaSet précédent si nécessaire
kubectl delete replicaset echo-replicaset

# Déployer le Deployment
kubectl apply -f k8s/deployment.yaml

# Vérifier le déploiement
kubectl get deployments
kubectl get replicasets
kubectl get pods -l app=echo

# Voir l'historique des déploiements
kubectl rollout history deployment/echo-deployment
```

### Option 4 : Créer un Service (pour accéder aux Pods)

```bash
# Créer le Service
kubectl apply -f k8s/service.yaml

# Vérifier le Service
kubectl get services
kubectl describe service echo-service
```

### Option 5 : Créer un Ingress (accès HTTP externe)

```bash
# Activer le plugin ingress nginx sur minikube
minikube addons enable ingress

# Vérifier que le contrôleur nginx est déployé
kubectl get pods -n ingress-nginx

# Déployer l'Ingress
kubectl apply -f k8s/ingress.yaml

# Vérifier l'Ingress
kubectl get ingress
kubectl describe ingress echo-ingress
```

## Test

### Test du Pod simple
```bash
kubectl port-forward pod/echo-pod 8080:8080
```

### Test du ReplicaSet ou Deployment
```bash
# Connecter à un Pod spécifique (remplacer POD_NAME par le nom du Pod)
kubectl get pods -l app=echo
kubectl port-forward pod/<POD_NAME> 8080:8080
```

### Test du Service (port-forwarding)
```bash
# Créer un port forwarding vers le Service
kubectl port-forward service/echo-service 8080:8080

# Dans un autre terminal, tester l'API
curl http://localhost:8080/stats
curl http://localhost:8080/ping
```

### Test de l'Ingress

#### 1. Configuration du DNS local (Windows)
Modifiez `C:\Windows\System32\drivers\etc\hosts` et ajoutez :
```
127.0.0.1    test.local
```

#### 2. Port forwarding vers le contrôleur Ingress
```bash
kubectl port-forward -n ingress-nginx svc/ingress-nginx-controller 80:80
```

#### 3. Tester l'accès via le domaine
```bash
# Test du endpoint /stats
curl http://echo.local/stats

# Test du endpoint /ping
curl http://echo.local/ping

# Faire plusieurs requêtes pour voir le load balancing
for i in {1..10}; do 
  curl http://echo.local/stats 2>/dev/null | jq '.instance_id'
done
```

### Tester l'API dans un autre terminal
```bash
# Test du endpoint /ping
curl http://localhost:8080/ping

```

## Suppression des ressources
```bash
kubectl delete ingress echo-ingress             # Supprimer l'Ingress
kubectl delete service echo-service             # Supprimer le Service
kubectl delete pod echo-pod                     # Supprimer le Pod
kubectl delete replicaset echo-replicaset       # Supprimer le ReplicaSet
kubectl delete deployment echo-deployment       # Supprimer le Deployment
```

## Architecture

```
Internet (http://echo.local)
    ↓
Ingress (nginx) - contrôle d'accès HTTP
    ↓
Service (echo-service:8080) - load balancing
    ↓
Deployment (4 réplicas)
    ├── Pod 1 (port 8080)
    ├── Pod 2 (port 8080)
    ├── Pod 3 (port 8080)
    └── Pod 4 (port 8080)
```

## Endpoints disponibles

- **GET /stats** : Retourne les statistiques (nombre de requêtes, uptime, instance_id)
- **GET /ping** : Retourne les headers de la requête
- **Autres chemins** : Retournent une erreur 404
