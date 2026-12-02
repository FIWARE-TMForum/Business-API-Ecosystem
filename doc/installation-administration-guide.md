# Installation and Administration Guide

This guide explains how to deploy the Business API Ecosystem (BAE) with Docker, Docker Compose, or Kubernetes. All
components are distributed as container images; use them for development environments as well as for production.

The configuration of each component is described in the [Configuration Guide](configuration-guide.md), and the
settings managed through the web interface in the [Administrator Guide](admin-guide.md).

<!-- stack-versions:start -->
(component-versions)=
## Component versions

This guide and the reference deployment files use the versions of the release `2026.12.01`, generated from the
project's [stack definition](https://github.com/FIWARE-TMForum/Business-API-Ecosystem/blob/master/stack.yaml):

| Component | Version | Image |
| --- | --- | --- |
| Logic Proxy | 12.0.0 | `fiware/biz-ecosystem-logic-proxy:12.0.0` |
| BAE Frontend | 3.0.0 | Included in the Logic Proxy image |
| Charging Backend | 12.0.0 | `fiware/biz-ecosystem-charging-backend:12.0.0` |
| TM Forum APIs | 2.2.1 | `quay.io/fiware/tmforum-all-in-one:2.2.1` |
<!-- stack-versions:end -->

## Architecture

A marketplace deployment is made of the following services:

| Service | Image | Purpose |
| --- | --- | --- |
| Logic Proxy | `fiware/biz-ecosystem-logic-proxy` | Entry point of the marketplace. It serves the web frontend, authenticates users, and validates and forwards the requests to the other services. |
| Charging Backend | `fiware/biz-ecosystem-charging-backend` | Pricing, billing, payments, usage accounting, uploaded files, notifications, and plugins. |
| TM Forum APIs | `quay.io/fiware/tmforum-all-in-one`, or one `quay.io/fiware/tmforum-<module>` image per API | Catalogs, inventories, orders, parties, bills, usage, quotes, and documents, stored in an NGSI-LD broker. |
| NGSI-LD broker | For example, `scorpiobroker/all-in-one-runner` with PostgreSQL, or Orion-LD with MongoDB | Storage of the TM Forum entities. |
| MongoDB | `mongo` | Databases of the Logic Proxy and the Charging Backend. |
| Identity provider | For example, `fiware/idm` (Keyrock) or Keycloak | User login and roles. |

The frontend is included in the Logic Proxy image. Optional integrations, such as the
[TMF Search Engine](https://github.com/SEAMWARE/tmf-search-engine), the Quote Management service, the analytics
service, or a data space connector, are deployed separately and connected through the
[Configuration Guide](configuration-guide.md) and the [Administrator Guide](admin-guide.md).

(installation-with-docker)=
## Docker images

| Image | Registry |
| --- | --- |
| `fiware/biz-ecosystem-logic-proxy` | [Docker Hub](https://hub.docker.com/r/fiware/biz-ecosystem-logic-proxy/) |
| `fiware/biz-ecosystem-charging-backend` | [Docker Hub](https://hub.docker.com/r/fiware/biz-ecosystem-charging-backend/) |
| `quay.io/fiware/tmforum-all-in-one` and `quay.io/fiware/tmforum-<module>` | [Quay](https://quay.io/organization/fiware) |

Use the tags listed in [Component versions](#component-versions). The images are configured through environment variables, as
described in the [Configuration Guide](configuration-guide.md).

### Persistent data

Mount persistent storage for:

| Service | Path or data |
| --- | --- |
| Charging Backend | `/opt/business-ecosystem-charging-backend/src/media`: uploaded files and generated invoices, in the `assets` and `bills` subdirectories. |
| Charging Backend | `/opt/business-ecosystem-charging-backend/src/wstore/asset_manager/resource_plugins/plugins`: installed plugins. All the Charging Backend replicas must share it. |
| Charging Backend | `/opt/business-ecosystem-charging-backend/src/plugins`: optional directory to provide plugin packages to the command-line tools. |
| MongoDB | Its data directory, which holds the Logic Proxy and Charging Backend databases, including the settings saved through Administration. |
| NGSI-LD broker | The broker's database, which holds all the TM Forum entities. |
| Identity provider | Its database, with the users, organizations, applications, and roles. |

The Logic Proxy does not need persistent storage. Its `/opt/business-ecosystem-logic-proxy/themes` directory is only
used by the legacy portal; see [Selecting the theme](configuration-guide.md#selecting-the-theme).

(installation-with-docker-compose)=
## Docker Compose

The repository includes a reference Compose file in
[`docker/compose`](https://github.com/FIWARE-TMForum/Business-API-Ecosystem/tree/master/docker/compose). It deploys
the Logic Proxy, the Charging Backend, the all-in-one TM Forum APIs with the Scorpio broker, MongoDB, and FIWARE
Keyrock as identity provider, with the default BAE theme. Quotes, tenders, analytics, and search are disabled until
their services are deployed.

Requirements:

- [Docker](https://docs.docker.com/engine/install/) with [Docker Compose](https://docs.docker.com/compose/install/) v2.
- About 6 GB of memory for the containers.

### 1. Prepare the configuration

Copy the files of `docker/compose` and create the `.env` file from the example:

```bash
cd docker/compose
cp .env.example .env
```

| Variable | Purpose |
| --- | --- |
| `BAE_PUBLIC_URL` | Public URL of the marketplace, used by the browser. Default: `http://proxy.docker:8004`. |
| `BAE_PORT` | Host port of the Logic Proxy. |
| `IDM_PUBLIC_URL` | URL of Keyrock. It must be reachable both by the browser and by the Logic Proxy container. Default: `http://idm.docker:3000`. |
| `IDM_PORT` | Host port of Keyrock. |
| `IDM_DB_PASSWORD`, `IDM_ADMIN_EMAIL`, `IDM_ADMIN_PASSWORD` | Keyrock database password and initial administrator account. |
| `OAUTH2_CLIENT_ID`, `OAUTH2_CLIENT_SECRET`, `OIDC_KEY` | Credentials of the marketplace application in Keyrock, completed in step 3. |
| `PROXY_VERSION`, `CHARGING_VERSION`, `TMF_VERSION` | Image tags. The defaults are the [component versions](#component-versions). |

The default URLs use the `proxy.docker` and `idm.docker` host names, which are also the names of the services inside
the Compose network. For a local deployment, map them to your machine in the hosts file (`/etc/hosts` on Linux and
macOS):

```text
127.0.0.1 proxy.docker idm.docker
```

### 2. Start the services

```bash
docker compose up -d
docker compose ps
```

The first start takes a few minutes while the databases and the TM Forum APIs initialize. The Charging Backend waits
until the TM Forum APIs answer.

### 3. Register the marketplace in the identity provider

1. Open Keyrock at `IDM_PUBLIC_URL` and sign in with `IDM_ADMIN_EMAIL` and `IDM_ADMIN_PASSWORD`.
2. Register a new application, with `BAE_PUBLIC_URL` as **URL** and `BAE_PUBLIC_URL/auth/fiware/callback` as
   **Callback URL**. Select the *Authorization Code* and *Refresh Token* grant types.
3. Create the application roles `admin`, `seller`, `customer`, and `orgAdmin`, and assign them to the users and
   organizations; see [Identity Management](configuration-guide.md#identity-management).
4. Enable OpenID Connect for the application and copy its JWT secret.
5. Set `OAUTH2_CLIENT_ID` and `OAUTH2_CLIENT_SECRET` to the application's OAuth2 credentials, and `OIDC_KEY` to the
   JWT secret, in `.env`.
6. Apply the changes:

   ```bash
   docker compose up -d proxy
   ```

Open `BAE_PUBLIC_URL` in the browser and sign in. A user with the `admin` role can then complete the marketplace
setup in **Administration**, starting with the default catalog and the categories; see the
[Administrator Guide](admin-guide.md).

### Operation

| Task | Command |
| --- | --- |
| View the logs of a service | `docker compose logs -f proxy` |
| Stop the deployment | `docker compose down` |
| Stop it and delete all data | `docker compose down -v` |
| Upgrade | Update the versions in `.env`, then run `docker compose pull` and `docker compose up -d`. |

To adapt the deployment, add the variables of the [Configuration Guide](configuration-guide.md) to the services
of the Compose file. For example, set `BAE_CB_PAYMENT_METHOD` and the provider credentials to enable payments, or
connect another identity provider. For a production deployment:

- Publish the Logic Proxy through a reverse proxy or ingress with TLS, and set `BAE_PUBLIC_URL` to its public URL.
- Do not publish the ports of the other services.
- Replace the example passwords, and use an identity provider deployment suited for production.
- Back up the volumes of MongoDB, the broker database, and the Charging Backend.

(installation-with-kubernetes)=
## Kubernetes

The Business API Ecosystem is deployed in Kubernetes with the Helm charts of the
[FIWARE Helm charts repository](https://github.com/FIWARE/helm-charts):

| Chart | Deploys |
| --- | --- |
| [`business-api-ecosystem`](https://github.com/FIWARE/helm-charts/tree/main/charts/business-api-ecosystem) | The Logic Proxy and the Charging Backend. |
| [`tm-forum-api`](https://github.com/FIWARE/helm-charts/tree/main/charts/tm-forum-api) | The TM Forum APIs, as one all-in-one deployment or one deployment per API. |

The same repository provides charts for the other services, such as
[`scorpio-broker-aaio`](https://github.com/FIWARE/helm-charts/tree/main/charts/scorpio-broker-aaio) or
[`orion`](https://github.com/FIWARE/helm-charts/tree/main/charts/orion) for the broker, and
[`keyrock`](https://github.com/FIWARE/helm-charts/tree/main/charts/keyrock) for the identity provider. Deploy MongoDB
with the chart or operator of your choice.

Requirements:

- A Kubernetes cluster and [Helm](https://helm.sh/) 3.
- MongoDB, an NGSI-LD broker, and an identity provider reachable from the cluster.
- An ingress controller, or OpenShift routes, to publish the marketplace.

Add the chart repository:

```bash
helm repo add fiware https://fiware.github.io/helm-charts
helm repo update
```

### 1. Deploy the TM Forum APIs

The following values deploy the all-in-one APIs connected to a Scorpio broker, with the configuration described in
[Configuring the TMF APIs](configuration-guide.md#configuring-the-tmf-apis). With `fullnameOverride: tm-forum-api`,
the APIs are available in the cluster at `http://tm-forum-api-svc:8080`.

```yaml
# tmf-values.yaml
fullnameOverride: tm-forum-api
allInOne:
  enabled: true
  image:
    tag: "2.2.1" # stack: apis
defaultConfig:
  serverHost: http://tm-forum-api-svc:8080
  ngsiLd:
    url: http://scorpio:9090
  additionalEnvVars:
    - name: API_EXTENSION_ENABLED
      value: "true"
    - name: MICRONAUT_ENVIRONMENTS
      value: scorpio,in-memory
    - name: GENERAL_NGSILD_OR_QUERY_VALUE
      value: "|"
    - name: GENERAL_NGSILD_OR_QUERY_KEY
      value: "|"
    - name: GENERAL_INCLUDE_ATTRIBUTE_IN_LIST
      value: "true"
    - name: GENERAL_ENCLOSE_QUERY
      value: "true"
```

```bash
helm install tmf fiware/tm-forum-api -n marketplace --create-namespace -f tmf-values.yaml
```

`allInOne.image.tag` selects the API release; without it, the chart's `appVersion` is used. See the chart's
README for its other options, such as the broker read timeout (`defaultConfig.ngsiLd.readTimeout`), caches, or
ingress.

### 2. Deploy the marketplace

The following values deploy the Logic Proxy and the Charging Backend, connected to the APIs above, to a MongoDB
service named `mongodb`, and to a Keyrock instance, and publish the marketplace through an ingress:

```yaml
# bae-values.yaml
externalUrl: https://marketplace.example.org

oauth:
  provider: fiware
  server: https://idm.example.org
  clientId: <client-id>
  clientSecret: <client-secret>
  callbackPath: /auth/fiware/callback
  oidc: true
  adminrole: admin
  sellerrole: seller
  customerrole: customer
  orgadminrole: orgAdmin

tmForum:
  catalog: {host: tm-forum-api-svc, port: 8080, path: /tmf-api/productCatalogManagement/v4}
  resources: {host: tm-forum-api-svc, port: 8080, path: /tmf-api/resourceCatalog/v4}
  services: {host: tm-forum-api-svc, port: 8080, path: /tmf-api/serviceCatalogManagement/v4}
  inventory: {host: tm-forum-api-svc, port: 8080, path: /tmf-api/productInventory/v4}
  resourceInventory: {host: tm-forum-api-svc, port: 8080, path: /tmf-api/resourceInventoryManagement/v4}
  serviceInventory: {host: tm-forum-api-svc, port: 8080, path: /tmf-api/serviceInventory/v4}
  party: {host: tm-forum-api-svc, port: 8080, path: /tmf-api/party/v4}
  customer: {host: tm-forum-api-svc, port: 8080, path: /tmf-api/customerManagement/v4}
  ordering: {host: tm-forum-api-svc, port: 8080, path: /tmf-api/productOrderingManagement/v4}
  billing: {host: tm-forum-api-svc, port: 8080, path: /tmf-api/accountManagement/v4}
  customerBill: {host: tm-forum-api-svc, port: 8080, path: /tmf-api/customerBillManagement/v4}
  usage: {host: tm-forum-api-svc, port: 8080, path: /tmf-api/usageManagement/v4}

bizEcosystemLogicProxy:
  statefulset:
    image:
      tag: "12.0.0" # stack: proxy
  nodeEnvironment: production
  collectStaticCommand: "False"
  db: {host: mongodb, port: 27017, user: bae, password: <db-password>, database: belp_db}
  purchaseEnabled: true
  dataSpaceEnabled: true
  ingress:
    enabled: true
    hosts:
      - host: marketplace.example.org
        paths: ["/"]

bizEcosystemChargingBackend:
  deployment:
    image:
      tag: "12.0.0" # stack: charging
  db: {host: mongodb, port: 27017, user: bae, password: <db-password>, database: charging_db}
  payment:
    method: "None"
  extraEnvVars:
    - name: BAE_CB_BILLING_ENGINE
      value: local
```

```bash
helm install bae fiware/business-api-ecosystem -n marketplace -f bae-values.yaml
```

Register the marketplace in the identity provider as described for [Docker Compose](#3-register-the-marketplace-in-the-identity-provider),
using `externalUrl` as the application URL and `externalUrl/auth/fiware/callback` as callback URL.

The chart's README lists all its values. Take into account:

- **Image versions.** The charts deploy the image versions of their own release by default. Set the image tags to the
  [component versions](#component-versions), as in the examples.

- **Feature defaults.** The chart sets the feature switches of the Logic Proxy, such as `purchaseEnabled`,
  `quoteEnabled`, `tenderingEnabled`, or `dataSpaceEnabled`, to `false` unless they are set in the values. As described
  in [Settings managed through Administration](configuration-guide.md#settings-managed-through-administration), they
  are only defaults; marketplace administrators can change them in **Administration → Features**.
- **Local billing.** The chart does not set `BAE_CB_BILLING_ENGINE`. Set it to `local` through
  `bizEcosystemChargingBackend.extraEnvVars`, as in the example, so that the billing, payment, and usage collection
  jobs are scheduled.
- **Other settings.** Use `bizEcosystemChargingBackend.extraEnvVars` (or `extraEnvVarsSecret` for sensitive values)
  for Charging Backend variables without a chart value. The Logic Proxy settings are limited to the chart values.
- **Theme.** The default BAE theme is applied without configuration. The chart only sets `BAE_LP_THEME` when
  `bizEcosystemLogicProxy.theme.enabled` is `true`, which also copies a legacy portal theme from the image set in
  `theme.image`.
- **Secrets.** Set `bizEcosystemLogicProxy.existingSecret` and `bizEcosystemChargingBackend.existingSecret` to read
  the passwords and client secrets from existing Kubernetes Secrets instead of the values.
- **Persistence.** The Charging Backend files are stored in the PVC of `bizEcosystemChargingBackend.media`. Enable
  `bizEcosystemChargingBackend.plugins` to keep the installed plugins in a PVC.
- **Unused values.** `bizEcosystemLogicProxy.elastic.*` configures a legacy index and has no effect.

To upgrade, update the chart repository and run `helm upgrade` with the same values files.

## Installing plugins

Plugins can be installed from **Administration → Plugins** in the web interface or with the Charging Backend's
management commands. See [Managing plugins](plugins-guide.md#managing-plugins) in the Plugins Guide.

## Sanity check procedures

The sanity checks verify that an installation is ready to be tested.

### Services

Check that all the services are running: `docker compose ps` or `kubectl get pods -n marketplace`. Then check the
Logic Proxy and its connection to the TM Forum APIs, replacing the URL with `BAE_PUBLIC_URL` or `externalUrl`:

```bash
curl -s -o /dev/null -w '%{http_code}\n' https://marketplace.example.org/config
curl -s -o /dev/null -w '%{http_code}\n' "https://marketplace.example.org/catalog/productOffering?limit=1"
```

Both requests must return `200`. In the logs of the Charging Backend, check that it connected to MongoDB and that
`Customer bill webhook listener started successfully` is reported.

### End-to-end test

This test requires an identity-provider user with the `admin` and `seller` roles.

1. Open the marketplace in the browser. The home page of the marketplace is displayed.
2. Select **Login**, and sign in with the user in the identity provider.
3. Open the user menu and check that it includes **My Offerings**, and **Administration** for the personal session.

   ![User menu with the marketplace sections](images/installation/sanity-user-menu.png)

4. Open **My Offerings → Catalogues** and create a catalogue with a name and a description.
5. Check that the new catalogue is listed.

   ![Catalogue list in My Offerings](images/installation/sanity-catalogues.png)
