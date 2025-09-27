# SRE Demo with Kubernetes, Prometheus, and Grafana

This project demonstrates how to run a simple Flask app (`sre-demo`) in Kubernetes, collect metrics with **Prometheus**, and visualize them with **Grafana**.

---

## 📦 Prerequisites

* [Docker](https://docs.docker.com/get-docker/)
* [Kind](https://kind.sigs.k8s.io/)
* [Kubectl](https://kubernetes.io/docs/tasks/tools/)
* [Helm](https://helm.sh/docs/intro/install/)

---

## 🚀 Setup

### 1. Build and Load the App Image

```bash
docker build -t sre-demo:latest ./app
kind load docker-image sre-demo:latest --name sre-demo
```

### 2. Deploy the App to Kubernetes

Apply the manifests:

```bash
kubectl apply -f k8s/deployment.yaml
kubectl apply -f k8s/service.yaml
```

Check pods:

```bash
kubectl get pods
```

Port-forward the service:

```bash
kubectl port-forward svc/sre-demo 8080:8080
```

Test the app:

```bash
curl http://localhost:8080/health
curl http://localhost:8080/api
curl http://localhost:8080/metrics
```

---

### 3. Install Prometheus (Helm)

```bash
helm repo add prometheus-community https://prometheus-community.github.io/helm-charts
helm repo update
helm install prometheus prometheus-community/prometheus --namespace monitoring --create-namespace
```

Access Prometheus:

```bash
kubectl -n monitoring port-forward svc/prometheus-server 9090:80
```

Visit: [http://localhost:9090](http://localhost:9090)

Check scrape targets:

```
http://localhost:9090/targets
```

---

### 4. Install Grafana (Helm)

```bash
helm repo add grafana https://grafana.github.io/helm-charts
helm repo update
helm install grafana grafana/grafana --namespace monitoring
```

Access Grafana:

```bash
kubectl -n monitoring port-forward svc/grafana 3000:80
```

Visit: [http://localhost:3000](http://localhost:3000)

Get password:

```bash
kubectl get secret --namespace monitoring grafana -o jsonpath="{.data.admin-password}" | base64 --decode ; echo
```

Login with:

* **User:** `admin`
* **Password:** (from above)

---

## 📊 Setup Grafana

### 1. Add Prometheus as a Data Source

* Go to **Connections → Data sources → Add data source**
* Select **Prometheus**
* Set URL:

  ```
  http://prometheus-server.monitoring.svc.cluster.local:80
  ```
* Save & Test

### 2. Import a Dashboard

* Go to **Dashboards → New → Import**
* Enter ID `1860` (Prometheus stats)
* Or upload a JSON file

### 3. Create Custom Panels

Example PromQL queries:

* **Uptime check:**

  ```promql
  up{job="sre-demo"}
  ```
* **HTTP request count:**

  ```promql
  flask_http_request_total
  ```
* **Latency (avg over 5m):**

  ```promql
  rate(flask_request_latency_seconds_sum[5m]) / rate(flask_request_latency_seconds_count[5m])
  ```

---

## ✅ Testing Flow

1. **App:**

   ```bash
   curl http://localhost:8080/api
   curl http://localhost:8080/metrics
   ```

2. **Prometheus:**
   Visit [http://localhost:9090/targets](http://localhost:9090/targets) → confirm `sre-demo` is scraped.

3. **Grafana:**
   Import dashboards or create panels → query Prometheus → visualize results.

---

## 🧹 Cleanup

```bash
kubectl delete namespace monitoring
kubectl delete -f k8s/
kind delete cluster --name sre-demo
```

---

## 📖 References

* [Prometheus Docs](https://prometheus.io/docs/)
* [Grafana Docs](https://grafana.com/docs/)
* [Helm Charts](https://artifacthub.io/)
