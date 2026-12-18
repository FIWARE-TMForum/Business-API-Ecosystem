# Configuration Guide

This guide explains the deployment configuration for the Business API Ecosystem components. Use the configuration
files and environment variables of each service to set its database connections, service endpoints, authentication,
and integration settings. The hostnames and URLs in the examples describe an illustrative deployment; replace them
with the addresses used by your environment.

| Component | Configuration entry points |
| --- | --- |
| Logic Proxy | `config.js`, supported environment overrides, and configuration saved in MongoDB. |
| Charging Backend | `src/settings.py`, `src/services_settings.py`, supported environment overrides, and saved email configuration. |
| BAE Frontend | `src/environments/` and theme definitions at build time, and the proxy's `/config` response at startup. |
| TMF APIs | Micronaut `application.yaml` files, profiles, and environment overrides. |
| TMF Search Engine | Service environment variables and the settings described in its own configuration guide. |

Marketplace administrators manage selected runtime settings through the web interface, as described in the
[Administrator Guide](admin-guide.md). For those settings, the deployment configuration only provides an **initial
default**: once a value is saved through Administration, the saved value is used and later changes to the environment
variable or configuration file have no effect. See [Settings managed through Administration](#settings-managed-through-administration).
In the tables of this guide, these variables are marked as *Default; managed in Administration*.

Restart the affected service after changing its deployment files or environment variables. Rebuild the frontend after
changing its build-time environment; reload the browser after changing runtime settings.

(settings-managed-through-administration)=
## Settings managed through Administration

Some settings can be changed at runtime in **Administration**, as described in the [Administrator Guide](admin-guide.md).
The deployment configuration of these settings is only a default. The saved values are stored in MongoDB, survive
restarts, and take precedence over the deployment configuration:

| Administration screen | Deployment default | How the saved value takes precedence |
| --- | --- | --- |
| Features | `BAE_LP_*_ENABLED` variables and `config.js`, see the table below. | Each switch is stored separately once saved. Saving the **Features** screen stores all of them, so after the first save the environment variables no longer change any feature. |
| Search | `BAE_LP_SEARCH_URL` (file default `http://host.docker.internal:8000`). **Use query keyword** has no deployment setting and defaults to off. | Once the screen is saved, the saved URL and keyword format replace the default. Saving an empty URL disables the search integration, regardless of the environment. |
| Analytics | `BAE_LP_ANALYTICS_ENABLED`, `BAE_LP_ANALYTICS_URL`, `BAE_LP_ANALYTICS_DASHBOARDS`, and `BAE_LP_ANALYTICS_SUPERSET_GUEST_TOKEN_PATH`. `BAE_LP_ANALYTICS_DASHBOARDS` holds the dashboards list as JSON, in the format described in [Analytics](admin-guide.md#admin-analytics); if it is missing or invalid, no dashboards are configured. | Once saved, the whole analytics configuration comes from the saved values; none of these variables is used any more. |
| Search & filters | None. The default is the `catalogFirstLevel` mode without additional filters. | Only configurable through Administration. |
| Default catalog | None. | Only configurable through Administration; the proxy stores the catalog ID. |
| Email | Charging Backend `BAE_CB_EMAIL_*` and `BAE_CB_NOTIFICATION_RECIPIENT_EMAIL*` variables, see [Email notifications](#email-notifications). | The variables are copied to the database the first time the email configuration is used, and are ignored afterwards. |

The feature switches and their deployment defaults are:

| Feature | Configuration key | Environment variable | Default |
| --- | --- | --- | --- |
| Quotes | `quotesEnabled` | `BAE_LP_QUOTE_ENABLED` | `true` |
| Purchases | `purchaseEnabled` | `BAE_LP_PURCHASE_ENABLED` | `true` |
| Tendering | `tenderingEnabled` | `BAE_LP_TENDERING_ENABLED` | `true` |
| Data space | `dataSpaceEnabled` | `BAE_LP_DATASPACE_ENABLED` | `true` |
| DSP | `dspEnabled` | `BAE_LP_DSP_ENABLED` | `false` |
| Catalog management | `catalogManagementEnabled` | `BAE_LP_CATALOG_MANAGEMENT_ENABLED` | `true` |
| Launch validation | `launchValidationEnabled` | `BAE_LP_LAUNCH_VALIDATION_ENABLED` | `false` |
| Sovereignty assessment | `sovereigntyAssessmentEnabled` | `BAE_LP_SOVEREIGNTY_ASSESSMENT_ENABLED` | `false` |
| Tender dev actions | `tenderDevButtonsOpenCloseEnabled` | `BAE_LP_TENDER_DEV_BUTTON_ENABLED` | `false` |

The values are `true` or `false`. A variable that is not set keeps the default of the table, or the value set in
`config.js`.

There is no reset action in Administration. To return a setting to deployment control, delete the saved document
from the proxy's MongoDB `config` collection (documents with `id` `feature-flags`, `search`, or `analytics`), or the
saved email configuration from the Charging Backend database, and restart the service.

Database connections, API endpoints, authentication providers, role mappings, service credentials, and other settings
without an Administration control remain deployment configuration. Enabling a feature in the interface does not
configure its supporting service connection or credentials.

### Search engine integration

The Logic Proxy integrates with [TMF Search Engine](https://github.com/SEAMWARE/tmf-search-engine), which indexes TMF
resources in Elasticsearch and provides product-offering and catalog searches. Save its base URL through
**Administration → Search**. `BAE_LP_SEARCH_URL` is only the *default; managed in Administration*: it is used until the
Search screen is saved for the first time. With this service, leave **Use query keyword** switched off so the
proxy sends keywords through `/api/SearchProduct/<keyword>` and `/api/SearchCatalog/<keyword>`.

Coordinate the marketplace's **Search & filters** settings with the following variables in the search engine deployment:

| Search engine variable | Relationship to marketplace filters |
| --- | --- |
| `CATEGORY_FILTER_MODE` | `flat` combines all selected categories with OR. `grouped` combines values within the same category root with OR, and combines different roots with AND. |
| `TMF_DEFAULT_CATALOG_ID` | In grouped mode, set this to the default catalog ID displayed in **Administration → Default catalog**. The engine builds its category groups from this catalog's root categories and descendants. |
| `EXTRA_SEARCH_FILTERS` | Defines additional filter names and the mappers used to index their values. Match each configured frontend filter's **Name** to the corresponding engine definition. |

The engine rebuilds the category-group lookup during indexing. When changing the category hierarchy, allow the indexer
to refresh it before checking the resulting grouped searches. Primary category selection in the frontend and category
combination in the search engine are configured independently: `catalogFirstLevel`/`rooted` controls the displayed
hierarchy, while `flat`/`grouped` controls how selected category values are combined.

For example, the configured **Procurement type** filter in the Administrator Guide uses this search engine definition:

```json
[
  {
    "name": "procurementType",
    "mapper": "dome:map_procurement_type"
  }
]
```

Include this entry in the search engine's `EXTRA_SEARCH_FILTERS` array. Its mapper derives `online` or `tailored` from
the offering's first price plan. After changing the filter definitions, run a full reindex as described in the engine's
[configuration guide](https://github.com/SEAMWARE/tmf-search-engine/blob/main/doc/configuration-guide.md).
The [custom mapping guide](https://github.com/SEAMWARE/tmf-search-engine/blob/main/doc/custom-mapping-guide.md) covers
the supplied mappers and additional deployment-specific filters.

## Configuring the Charging Backend

The [Charging Backend](https://github.com/FIWARE-TMForum/business-ecosystem-charging-backend) reads its deployment
settings from `src/settings.py`, which imports service URLs from `src/services_settings.py`. Supported environment
variables override the corresponding file values. Configure these variables in the Charging Backend process or container.

Boolean environment settings in this component use the case-sensitive strings `True` and `False`. For example:

```bash
export BAE_CB_PROPAGATE_TOKEN=True
export BAE_CB_VERIFY_REQUESTS=True
```

### Service endpoints

Provide the complete API base URL for each service, including its deployed base path. The backend appends resource paths
such as `/productOffering`, `/organization`, or `/customerBill` to these URLs.

| Setting | Environment variable | Service |
| --- | --- | --- |
| `SITE` | `BAE_SERVICE_HOST` | Public marketplace URL, used for generated links and payment return URLs. |
| `LOCAL_SITE` | `BAE_CB_LOCAL_SITE` | Charging Backend base URL, used in generated service references. |
| `CATALOG` | `BAE_CB_CATALOG` | Product Catalog Management API. |
| `PARTY` | `BAE_CB_PARTY` | Party Management API. |
| `RESOURCE_CATALOG` | `BAE_CB_RESOURCE_CATALOG` | Resource Catalog API. |
| `SERVICE_CATALOG` | `BAE_CB_SERVICE_CATALOG` | Service Catalog API. |
| `INVENTORY` | `BAE_CB_INVENTORY` | Product Inventory API. |
| `RESOURCE_INVENTORY` | `BAE_CB_RESOURCE_INVENTORY` | Resource Inventory API. |
| `SERVICE_INVENTORY` | `BAE_CB_SERVICE_INVENTORY` | Service Inventory API. |
| `ORDERING` | `BAE_CB_ORDERING` | Product Ordering Management API. |
| `ACCOUNT` | `BAE_CB_BILLING` | Account Management API, including billing accounts. |
| `BILLING` | `BAE_CB_CUSTOMER_BILL` | Customer Bill Management API. |
| `USAGE` | `BAE_CB_USAGE` | Usage Management API. |
| `AUTHORIZE_SERVICE` | `BAE_CB_AUTHORIZE_SERVICE` | Complete Logic Proxy usage-authorization endpoint. |
| `DOME_BILLING_URL` | `BAE_CB_DOME_BILLING_URL` | External DOME billing engine URL when using that billing mode. |
| - | `BAE_CB_VAT_URL` | Endpoint of the European Commission's Taxes in Europe Database (TEDB) VAT service, used to get the standard VAT rate of the customer's country when calculating prices. Default: `https://ec.europa.eu/taxation_customs/tedb/ws/`. Change it only to use a mirror or a test service. |

For example, with the all-in-one TMF API service reachable at `http://tmf:8632`:

```bash
export BAE_SERVICE_HOST=https://marketplace.example.org/
export BAE_CB_LOCAL_SITE=http://charging:8006/
export BAE_CB_CATALOG=http://tmf:8632/tmf-api/productCatalogManagement/v4
export BAE_CB_PARTY=http://tmf:8632/tmf-api/party/v4
export BAE_CB_INVENTORY=http://tmf:8632/tmf-api/productInventory/v4
export BAE_CB_ORDERING=http://tmf:8632/tmf-api/productOrderingManagement/v4
export BAE_CB_BILLING=http://tmf:8632/tmf-api/accountManagement/v4
export BAE_CB_CUSTOMER_BILL=http://tmf:8632/tmf-api/customerBillManagement/v4
export BAE_CB_AUTHORIZE_SERVICE=https://marketplace.example.org/authorizeService/apiKeys
```

Use the corresponding individual service URL when deploying the TMF modules separately. Keep these URLs consistent with
[the API base paths](#configuring-the-tmf-apis) and the Logic Proxy endpoint configuration.

### MongoDB

The backend uses Django's `djongo` database engine. Its file configuration has this structure:

```python
DATABASES = {
    "default": {
        "ENGINE": "djongo",
        "NAME": "wstore_db",
        "ENFORCE_SCHEMA": False,
        "CLIENT": {
            "host": "localhost"
        }
    }
}
```

| Environment variable | Purpose |
| --- | --- |
| `BAE_CB_MONGO_SERVER` | MongoDB host. The file default is `localhost`. |
| `BAE_CB_MONGO_PORT` | MongoDB port, converted to an integer. MongoDB's default port is `27017`. |
| `BAE_CB_MONGO_DB` | Database name. The file default is `wstore_db`. |
| `BAE_CB_MONGO_USER` | Optional database username. When provided, the backend sets `authSource` to the configured database name. |
| `BAE_CB_MONGO_PASS` | Database password. |
| `BAE_CB_MONGO_AUTH_MECHANISM` | Optional authentication mechanism passed to the MongoDB client. |

```bash
export BAE_CB_MONGO_SERVER=mongo
export BAE_CB_MONGO_PORT=27017
export BAE_CB_MONGO_DB=charging_db
export BAE_CB_MONGO_USER=charging
export BAE_CB_MONGO_PASS='<database-password>'
```

### Roles and operator identity

Use the same identity-provider role names in the Charging Backend and Logic Proxy.

| Setting in `settings.py` | Default | Environment variable |
| --- | --- | --- |
| `ADMIN_ROLE` | `admin` | `BAE_LP_OAUTH2_ADMIN_ROLE` |
| `PROVIDER_ROLE` | `Seller` | `BAE_LP_OAUTH2_SELLER_ROLE` |
| `CUSTOMER_ROLE` | `Buyer` | `BAE_LP_OAUTH2_CUSTOMER_ROLE` |
| `OPERATOR_ID` | Empty | `BAE_CB_OPERATOR_ID` |
| `RELATED_PARTY_SCHEMA_LOCATION` | Supplied related-party extension schema URL | `BAE_CB_RELATED_PARTY_SCHEMA_LOCATION` |

`SELLER_OPERATOR_ROLE` and `BUYER_OPERATOR_ROLE` are file settings, with defaults `SellerOperator` and `BuyerOperator`.
Set the operator ID to the identifier used by the marketplace operator's party record, and align it with
`BAE_LP_OPERATOR_ID` in the proxy.

### Billing engine and scheduled tasks

`BAE_CB_BILLING_ENGINE` selects the billing implementation:

| Value | Behavior |
| --- | --- |
| `local` | Calculates and manages billing within the Charging Backend. This is the `BILLING_ENGINE` setting's default. |
| `dome` | Uses the DOME billing integration at `BAE_CB_DOME_BILLING_URL`. |

For local billing, set the variable explicitly so the Docker entrypoint also registers and starts the billing cron jobs:

```bash
export BAE_CB_BILLING_ENGINE=local
```

`CRONJOBS` in `settings.py` defines the schedule. With local billing selected, the supplied jobs are:

| Management command | Scheduled times |
| --- | --- |
| `accounting_scheduler` | 00:00 daily. |
| `billing_scheduler` | 22:00, 01:00, and 05:00 daily. |
| `payment_scheduler` | 23:00 and 06:00 daily. |
| `retry_pending_terminations` | 03:00 daily. |

Times follow the cron service's timezone. The accounting scheduler collects usage from plugins with pull accounting (see
the [Plugins Guide](plugins-guide.md#usage-accounting)); it returns immediately when no such plugin is installed. The
billing scheduler creates bills for completed billing periods; the payment scheduler processes bills awaiting payment.
The termination job retries pending product terminations. With the `dome` billing mode, the supplied `CRONJOBS` list
contains the termination job only.

When the automatic payment of a recurring bill fails, the payment scheduler keeps retrying it during a grace period.
If the bill is still unpaid when the period ends, the product is terminated and the bill is closed.

| Environment variable | Purpose | Default |
| --- | --- | --- |
| `BAE_CB_PAYMENT_RECOVERY_GRACE_HOURS` | Hours since the first failed payment attempt before the product is terminated. Use a positive value shorter than the billing cycle of the subscriptions. | `72` |
| `BAE_CB_WEBHOOK_DEDUP_WINDOW` | Seconds a processed CustomerBill notification is remembered to ignore duplicate deliveries. The TM Forum API sends one notification per registered listener; a duplicate received after the window is processed again. | `3600` |

For a source installation, register the selected schedule from `src/` and run a cron service:

```bash
python3 manage.py crontab add
python3 manage.py crontab show
```

After changing `CRONJOBS`, replace the registered schedule:

```bash
python3 manage.py crontab remove
python3 manage.py crontab add
```

The optional HTTP scheduler endpoints for testing are enabled with `BAE_CB_BILLING_BY_HTTP_TEST_ENABLED=True`.

### Payment providers

`BAE_CB_PAYMENT_METHOD` selects a payment client independently of the billing engine. The file default is `dpas`.

| Value | Provider configuration |
| --- | --- |
| `dpas` | `BAE_CB_DPAS_CLIENT_API_URL` supplies the payment-start endpoint; `DPAS_KEY` supplies the key used to verify payment-provider tokens. |
| `paypal` | `BAE_CB_PAYPAL_CLIENT_ID` and `BAE_CB_PAYPAL_CLIENT_SECRET` supply the application credentials. |
| `stripe` | `BAE_CB_STRIPE_API_KEY` supplies the Stripe API key. |
| `redsys` | `BAE_CB_REDSYS_MERCHANT_CODE`, `BAE_CB_REDSYS_TERMINAL`, `BAE_CB_REDSYS_SECRET_KEY`, `BAE_CB_REDSYS_URL`, and `BAE_CB_REDSYS_QUERY_URL` configure the merchant and payment/query endpoints. |
| `None` | Selects the base payment client for deployments with payment processing disconnected, such as development environments. Use the literal string `None`. |

For example:

```bash
export BAE_CB_PAYMENT_METHOD=paypal
export BAE_CB_PAYPAL_CLIENT_ID='<paypal-client-id>'
export BAE_CB_PAYPAL_CLIENT_SECRET='<paypal-client-secret>'
```

The PayPal client's `MODE` constant in `src/wstore/charging_engine/payment_client/paypal_client.py` selects `sandbox` or
`live`. Its supplied value is `sandbox`. Stripe test integrations can additionally use `BAE_CB_STRIPE_TEST_API_BASE`
to direct requests to a test API endpoint.

(email-notifications)=
### Email notifications

The SMTP connection and the Contact us destination addresses are managed in
[Administration → Email](admin-guide.md#admin-email). The Charging Backend stores them in its database, and the
notification sender uses SMTP with STARTTLS and authentication.

The following variables are *defaults; managed in Administration*. The first time the email configuration is used (when
a notification is sent or the Email screen is opened), the Charging Backend copies them to the database. From then on,
the saved configuration is used and these variables are ignored; change the values in Administration instead.

| Environment variable | Email screen field | File default |
| --- | --- | --- |
| `BAE_CB_EMAIL_SMTP_SERVER` | SMTP Server | `wstore_smtp_server` |
| `BAE_CB_EMAIL_SMTP_PORT` | SMTP Port | `587` |
| `BAE_CB_EMAIL` | Source email | `wstore@email.com` |
| `BAE_CB_EMAIL_USER` | Email User | `email_user` |
| `BAE_CB_EMAIL_PASS` | Email Password | `wstore_email_passwd` |
| `BAE_CB_NOTIFICATION_RECIPIENT_EMAIL_GENERAL` | General inquiries destination email | Empty |
| `BAE_CB_NOTIFICATION_RECIPIENT_EMAIL_TECHNICAL` | Technical support destination email | Empty |
| `BAE_CB_NOTIFICATION_RECIPIENT_EMAIL_ONBOARDING` | Onboarding support destination email | Empty |
| `BAE_CB_NOTIFICATION_RECIPIENT_EMAIL_LEGAL` | Legal support destination email | Empty |
| `BAE_CB_NOTIFICATION_RECIPIENT_EMAIL` | Fallback for any destination above that is not set | Empty |

The file defaults of the SMTP settings are placeholders. Unless the variables are set before the first use, the
placeholders are saved and must be replaced in **Administration → Email**.

`BAE_CB_EMAIL` is also sent as the sender identity (`X-Email` header) in the requests of the payout and reporting
integrations; that use always follows the variable.

### Charging periods and currencies

Edit `CURRENCY_CODES` and `CHARGE_PERIODS` in `src/settings.py` to define the available currencies and charging periods.
Currencies are `(code, name)` pairs, for example `('EUR', 'Euro')`. The supplied period keys and durations are:

| Period key | Days |
| --- | --- |
| `day` | 1 |
| `week` | 7 |
| `month` | 30 |
| `quarter` | 90 |
| `year` | 365 |
| `quinquennial` | 1825 |

### Tokens and asset storage

| Setting or environment variable | Purpose |
| --- | --- |
| `BAE_CB_PROPAGATE_TOKEN` | Whether the backend expects the user access token to be propagated from the proxy. Default: `True`. Align it with the proxy's token-propagation setting. |
| `BAE_CB_VERIFY_REQUESTS` | Certificate verification for outgoing requests that use this setting. Default: `True`. |
| `BAE_CB_MAX_UPLOAD_SIZE` | Maximum in-memory request size in bytes. Default: `52428800` (50 MiB). |
| `AWS_ENABLED` | Enables S3 asset storage with the value `True`. |
| `AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY` | Credentials for S3 asset storage. |
| `BUCKET_NAME` | S3 bucket used for assets. |
| `ACL_ENABLED` | Enables the configured S3 object ACL behavior with the value `True`. |
| `BAE_CB_PLUGIN_EXPANDED_MAX_BYTES` | Maximum total size of the extracted files of a plugin package. Default: `104857600` (100 MiB). |
| `BAE_CB_PLUGIN_ARCHIVE_MAX_ENTRIES` | Maximum number of entries in a plugin package. Default: `1000`. |
| `LOGLEVEL` | Log level of the Gunicorn server started by the Docker image, such as `debug`, `info`, or `warning`. Default: `info`. |

The frontend has its own upload-size setting, `MAX_FILE_SIZE`. Configure both limits for the files the deployment accepts.

## Configuring the Logic Proxy

The [Logic Proxy](https://github.com/FIWARE-TMForum/business-ecosystem-logic-proxy) reads `config.js` from the repository
root. Supported environment variables override the file settings at startup. Settings saved through Administration are
loaded from MongoDB as described [above](#settings-managed-through-administration).

Most Boolean environment switches in the proxy use lowercase `true` and `false`.

### Listening address and public URL

| Setting | Environment variable | Purpose |
| --- | --- | --- |
| `config.host` | `BAE_LP_HOST` | Proxy host used in generated internal URLs. The server listens on `config.port`. |
| `config.port` | `BAE_LP_PORT` | HTTP port; the supplied configuration uses `8004`. |
| `config.proxy` | `BAE_SERVICE_HOST` | Public origin, including scheme, host, and optional port, used when the proxy is reached through an ingress or reverse proxy. |
| `config.externalPortal` | `BAE_LP_EXTERNAL_PORTAL` | Public frontend URL, used for the OAuth2 login return to `/dashboard`. |
| `config.corsExposeRedirect` | `BAE_LP_CORS_EXPOSE_REDIRECT` | Exposes the redirect response header when set to `true`. |

```bash
export BAE_LP_HOST=proxy
export BAE_LP_PORT=8004
export BAE_SERVICE_HOST=https://marketplace.example.org/
export BAE_LP_EXTERNAL_PORTAL=https://marketplace.example.org
```

`config.proxyPrefix`, `config.portalPrefix`, `config.logInPath`, and `config.logOutPath` are configured in `config.js`.
The supplied prefixes are empty, and the login/logout paths are `/login` and `/logOut`.

Set `config.sessionSecret` in `config.js` to the session secret for the deployment; the supplied value is a
development placeholder.

For native HTTPS, set `BAE_LP_HTTPS_ENABLED=true` and provide the TLS files:

```bash
export BAE_LP_HTTPS_ENABLED=true
export BAE_LP_HTTPS_CERT=/certs/server.crt
export BAE_LP_HTTPS_KEY=/certs/server.key
export BAE_LP_HTTPS_CA=/certs/ca.crt
export BAE_LP_HTTPS_PORT=443
```

When TLS is terminated by an ingress and the proxy serves HTTP internally, keep `config.https.enabled=false` in the file
and leave `BAE_LP_HTTPS_ENABLED` unset.

### MongoDB and persisted configuration

The proxy uses MongoDB for its application data and persisted configuration, including the default catalog, feature
switches, search settings, analytics settings, and feedback. Configure its database connection with:

| Environment variable | `config.mongoDb` property |
| --- | --- |
| `BAE_LP_MONGO_SERVER` | `server` |
| `BAE_LP_MONGO_PORT` | `port` |
| `BAE_LP_MONGO_DB` | `db` |
| `BAE_LP_MONGO_USER` | `user` |
| `BAE_LP_MONGO_PASS` | `password` |

```bash
export BAE_LP_MONGO_SERVER=mongo
export BAE_LP_MONGO_PORT=27017
export BAE_LP_MONGO_DB=belp
export BAE_LP_MONGO_USER=proxy
export BAE_LP_MONGO_PASS='<database-password>'
```

For authenticated connections, the proxy uses the configured database as the MongoDB authentication source. The search
engine's Elasticsearch connection is configured in the search engine service.

### Backend API endpoints

Each `config.endpoints` entry has a public `path`, a backend `apiPath`, `host`, `port`, and `appSsl` flag.

- `path` is the alias exposed by the proxy, such as `catalog`.
- `apiPath` is the base path on the target backend, such as `/tmf-api/productCatalogManagement/v4`.
- `host` and `port` identify the target service.
- `appSsl` selects HTTPS for that backend connection.

For example:

```javascript
config.endpoints.catalog = {
    path: 'catalog',
    apiPath: '/tmf-api/productCatalogManagement/v4',
    host: 'tmf',
    port: '8632',
    appSsl: false
};
```

This maps `/catalog/productOffering` at the proxy to
`http://tmf:8632/tmf-api/productCatalogManagement/v4/productOffering`.

The environment pattern is:

```bash
export BAE_LP_ENDPOINT_CATALOG_PATH=/tmf-api/productCatalogManagement/v4
export BAE_LP_ENDPOINT_CATALOG_HOST=tmf
export BAE_LP_ENDPOINT_CATALOG_PORT=8632
export BAE_LP_ENDPOINT_CATALOG_SECURED=false
```

`_PATH` sets the backend `apiPath`. Set the public alias through the entry's `path` property in `config.js`.

| `config.endpoints` key | Supplied public alias | Environment group used after `BAE_LP_ENDPOINT_` |
| --- | --- | --- |
| `catalog` | `catalog` | `CATALOG` |
| `resource` | `resource` | `RESOURCE` |
| `service` | `service` | `SERVICE` |
| `ordering` | `ordering` | `ORDERING` |
| `inventory` | `inventory` | `INVENTORY` |
| `resourceInventory` | `resourceInventory` | `RESOURCE_INVENTORY` |
| `serviceInventory` | `serviceInventory` | `SERVICE_INVENTORY` |
| `party` | `party` | `PARTY` |
| `account` | `account` | `BILLING` |
| `billing` | `billing` | `CUSTOMER_BILL` |
| `customer` | `customer` | `CUSTOMER` |
| `usage` | `usage` | `USAGE` |
| `charging` | `charging` | `CHARGING` |
| `rss` | `rss` | `RSS` |
| `quote` | `quote` | `QUOTE` |
| `document` | `document` | `DOCUMENT` |
| `revenue` | `revenue` | `REVENUE` |
| `invoicing` | `invoicing` | `INVOICING` |
| `search` | `search-bck` | `SEARCH` |

Most entries point to the TMF APIs. The others are:

| `config.endpoints` key | Target |
| --- | --- |
| `charging` | The Charging Backend. |
| `rss` | The revenue sharing models API of the Charging Backend. The proxy sends `/rss` requests to this host and port, rewriting the path to `/charging`, so set the group to the Charging Backend's host and port. It is not related to the former Revenue Sharing Service component, which is no longer used. |
| `revenue` | The external revenue engine that provides the revenue sharing dashboards shown in **Profile → Revenue sharing**. |
| `quote` | The Quote Management service. |
| `search` | The TMF Search Engine backend, used for organization searches. |

Each group supports `_PATH`, `_HOST`, `_PORT`, and `_SECURED`. Backend hostnames and ports must be reachable from the
proxy process. Configure Charging Backend service URLs to reach the corresponding services from its own process.

### Portal links and integrations

The following deployment settings are returned to the frontend or used to connect marketplace workflows to other services.

| Environment variable | Purpose |
| --- | --- |
| `BAE_LP_DOME_TRUST` | Trust/certification information link. |
| `BAE_LP_DOME_ABOUT` | About link. |
| `BAE_LP_DOME_REGISTER` | Provider registration link. |
| `BAE_LP_DOME_REGISTER_CUSTOMER` | Customer registration link. |
| `BAE_LP_DOME_PUBLISH` | Publishing information link. |
| `BAE_LP_DOME_REGISTRATION_FORM` | Registration form URL. |
| `BAE_LP_DOME_ONBOARDING_GUIDELINES` | Onboarding guide URL. |
| `BAE_LP_DOME_GUIDELINES` | General marketplace guidelines URL. |
| `BAE_LP_KNOWLEDGE_BASE_URL` | Knowledge-base URL. |
| `BAE_LP_TICKETING_URL` | Ticketing-system URL. |
| `BAE_LP_CHAT_URL` | Chat service URL. |
| `BAE_LP_MATOMO_ID`, `BAE_LP_MATOMO_URL` | Matomo site ID and tracker URL. |
| `BAE_LP_GOOGLE_TAG_MANAGER_ID` | Google Tag Manager container ID. |
| `BAE_LP_QUOTE_API` | Quote integration URL. |
| `BAE_LP_LEAR_URL` | LEAR integration URL. |
| `BAE_LP_COMPLIANCE_SERVER_URL` | Compliance service URL. |
| `BAE_LP_BILLING_ENGINE_URL` | Billing preview URL used by the proxy. |
| `BAE_LP_PAYMENT_GATEWAY` | Payment gateway link returned to the frontend. |
| `BAE_LP_PAYMENT_PROVIDER` | Payment-provider selection used by the proxy. |
| `BAE_LP_CONTACT_US_NOTIFICATION_URL` | Complete Charging Backend endpoint used to deliver Contact us notifications. |
| `BAE_LP_OPERATOR_ID` | Marketplace operator's party identifier. |
| `BAE_LP_PARTY_LOCATION` | Related-party extension schema URL. |
| `BAE_LP_PRICE_COMP_SCHEMA` | Price-component extension schema URL. |
| `BAE_LP_OFFERING_SCHEMA` | Offering extension schema URL. |

Without an explicit contact-notification URL, the proxy constructs the target from its Charging Backend endpoint and
`/charging/api/orderManagement/notify/configured`.

`BAE_LP_REVENUE_MODEL` sets the default operator revenue percentage, `BAE_LP_TAX_RATE` sets the tax percentage, and
`BAE_LP_USAGE_CHART` supplies the usage-chart URL. Percentage values are numbers from `0` to `100`.

### Outgoing connections

| Setting | Purpose |
| --- | --- |
| `HTTPS_PROXY` | Outbound HTTP proxy used for the requests to the verifiable-credential verifier. |
| TLS verification | The proxy sets `NODE_TLS_REJECT_UNAUTHORIZED=0` at startup, so it does not verify the TLS certificates of the backend services and integrations it calls. Protect the internal network between the proxy and these services accordingly. |

`BAE_LP_INDEX_URL` and `BAE_LP_INDEX_API_VERSION` configure a legacy Elasticsearch connection. The current proxy stores
its data in MongoDB and does not use them.

## Identity Management

Configure authentication in the Logic Proxy and align the returned role names with the Charging Backend.
The OAuth2/OIDC provider is selected through `config.oauth2.provider`; supported provider identifiers include `fiware`,
`keycloak`, `github`, `i4trust`, and `oidc-discover`. Verifiable-credential login uses `config.siop`.

### OAuth2 and OpenID Connect

For example, an OAuth2/OIDC configuration can be provided in `config.js`:

```javascript
config.oauth2 = {
    provider: 'fiware',
    server: 'https://identity.example.org',
    clientID: '<client-id>',
    clientSecret: '<client-secret>',
    callbackURL: 'https://marketplace.example.org/auth/fiware/callback',
    oidc: true,
    oidcScopes: 'openid',
    oidcDiscoveryURI: null,
    oidcTokenEndpointAuthMethod: 'client_secret_basic',
    key: '<oidc-key>',
    defaultRole: null,
    nonce: false
};

config.roles = {
    admin: 'admin',
    seller: 'Seller',
    customer: 'Buyer',
    orgAdmin: 'orgAdmin',
    certifier: 'certifier',
    sellerOperator: 'SellerOperator',
    buyerOperator: 'BuyerOperator'
};
```

Role mappings are top-level `config.roles` settings. The administrator, seller, customer, organization administrator,
and certifier mappings have the following environment overrides:

| Environment variable | Purpose |
| --- | --- |
| `BAE_LP_OAUTH2_ADMIN_ROLE` | Marketplace administrator role. |
| `BAE_LP_OAUTH2_SELLER_ROLE` | Seller role. |
| `BAE_LP_OAUTH2_CUSTOMER_ROLE` | Customer/buyer role. |
| `BAE_LP_OAUTH2_ORG_ADMIN_ROLE` | Organization administrator role. |
| `BAE_LP_OAUTH2_ORG_CERTIFIER_ROLE` | Certifier role. |

The OAuth2/OIDC connection settings are:

| Environment variable | Purpose |
| --- | --- |
| `BAE_LP_OAUTH2_PROVIDER` | Provider identifier. |
| `BAE_LP_OAUTH2_SERVER` | Identity provider base URL. |
| `BAE_LP_OAUTH2_CLIENT_ID` | OAuth2 client ID. |
| `BAE_LP_OAUTH2_CLIENT_SECRET` | OAuth2 client secret. |
| `BAE_LP_OAUTH2_CALLBACK` | Full callback URL registered with the identity provider. |
| `BAE_LP_OAUTH2_DEFAULT_ROLE` | Default role applied by the configured authentication integration. |
| `BAE_LP_OAUTH2_NONCE` | Nonce support, enabled with `true`. |
| `BAE_LP_OAUTH2_IS_LEGACY` | Legacy identity-provider behavior, enabled with `true`. |
| `BAE_LP_OIDC_ENABLED` | OpenID Connect support, enabled with `true`. |
| `BAE_LP_OIDC_SCOPES` | Requested OIDC scopes. |
| `BAE_LP_OIDC_DISCOVERY_URI` | Discovery URL for the discovery-based provider. |
| `BAE_LP_OIDC_TOKEN_AUTH_METHOD` | Token endpoint authentication method. |
| `BAE_LP_OIDC_KEY` | OIDC key setting. |
| `BAE_LP_OIDC_REALM` | Realm when using Keycloak. |
| `BAE_LP_OIDC_TOKEN_KEY` | Signing private key for the iShare integration. |
| `BAE_LP_OIDC_TOKEN_CRT` | Certificate for the iShare integration. |

For Keycloak, set `BAE_LP_OAUTH2_PROVIDER=keycloak` and `BAE_LP_OIDC_REALM` to the realm name. For discovery-based OIDC,
set `BAE_LP_OAUTH2_PROVIDER=oidc-discover` and provide the discovery URI, client credentials, callback, and scopes.

### Verifiable-credential login

Enable VC login with `BAE_LP_SIOP_ENABLED=true`. The proxy uses the `vc` provider and the verifier configuration below.

| Environment variable | Purpose |
| --- | --- |
| `BAE_LP_SIOP_IS_REDIRECTION` | Selects verifier redirection when `true`; otherwise the configured polling flow is used. |
| `BAE_LP_SIOP_CLIENT_ID` | Client identifier used for the login request. |
| `BAE_LP_SIOP_CALLBACK_PATH` | Full callback URL for the VC flow. |
| `BAE_LP_SIOP_REQUEST_URI` | URI used to retrieve the signed login request. |
| `BAE_LP_SIOP_PRIVATE_KEY` | Hex-encoded private signing key. |
| `BAE_LP_SIOP_PRIVATE_KEY_PEM` | PEM signing key used by the JWT signer when provided. |
| `BAE_LP_SIO_SIGN_ALGORITHM` | Signing algorithm; the supplied default is `ES256`. |
| `BAE_LP_SIOP_VERIFIER_HOST` | Verifier base URL. |
| `BAE_LP_SIOP_VERIFIER_QRCODE_PATH` | Verifier QR login path. |
| `BAE_LP_SIOP_VERIFIER_TOKEN_PATH` | Verifier token endpoint path. |
| `BAE_LP_SIOP_VERIFIER_JWKS_PATH` | Verifier JWKS path. |
| `BAE_LP_SIOP_ALLOWED_ROLES` | Comma-separated role names for the configured VC integration. |
| `BAE_LP_SIOP_OPERATORS` | Comma-separated operator identifiers. |

### External identity providers and login controls

`BAE_LP_EXT_LOGIN=true` enables the external identity-provider service. The iShare-related deployment values are
`BAE_EORI`, `BAE_TOKEN_KEY`, and `BAE_TOKEN_CRT`.

| Environment variable | Purpose |
| --- | --- |
| `BAE_LP_SHOW_LOCAL_LOGIN` | Displays local login when set to `true`. |
| `BAE_LP_PROPAGATE_TOKEN` | Propagates the user's access token to backend services when set to `true`. |
| `BAE_LP_ALLOW_LOCAL_EORI` | Enables locally supplied EORI values when set to `true`. |
| `BAE_LP_EDIT_PARTY` | Enables the configured party-editing behavior when set to `true`. |

## Configuring the frontend

The [BAE Frontend](https://github.com/Ficodes/BAE-Frontend) is not deployed on its own. Its compiled application is
served by the Logic Proxy from the `portal/bae-frontend` directory, so the frontend and the proxy share the same public
origin. The frontend is configured in two ways:

- At build time, through the files in `src/environments/` and the theme definitions compiled into the bundle.
- At startup, through the Logic Proxy's `/config` response.

| File | Build configuration |
| --- | --- |
| `src/environments/environment.ts` | Base environment file imported by the application. |
| `src/environments/environment.development.ts` | Replacement used by the development configuration. |
| `src/environments/environment.production.ts` | Replacement used by the production configuration, which is the default of `npm run build`. |

`BASE_URL` is the Logic Proxy base URL used by the browser. The production file leaves it empty, so the frontend calls
the proxy on its own origin, which is the case when it is served by the proxy.

The frontend loads `/config` during initialization and applies the returned role mappings, default catalog ID, feature
switches, search filters, analytics settings, portal links, tracking settings, and theme name. Configure these values
through the proxy or Administration, and reload the browser after changing them. Changes to the environment files or to
the themes require building the frontend and the Logic Proxy image again.

`MAX_FILE_SIZE` in the frontend environment controls accepted upload sizes in bytes. The supplied value is `3145728`
(3 MiB). Align it with the Charging Backend's `BAE_CB_MAX_UPLOAD_SIZE` and the upload limits of the deployment's ingress.

### Building the Logic Proxy image with the frontend

To deploy a frontend build, for example with a new theme or a modified environment file, package it in a Logic Proxy
image:

1. Build the frontend:

   ```bash
   npm install
   npm run build
   ```

   The compiled application is generated in `dist/bae-frontend`.

2. Replace the `portal/bae-frontend` directory of the Logic Proxy with the build:

   ```bash
   git clone https://github.com/FIWARE-TMForum/business-ecosystem-logic-proxy.git
   rm -rf business-ecosystem-logic-proxy/portal/bae-frontend
   cp -r dist/bae-frontend business-ecosystem-logic-proxy/portal/bae-frontend
   ```

3. Build the Logic Proxy image from the root of its repository:

   ```bash
   cd business-ecosystem-logic-proxy
   docker build -f docker/Dockerfile -t <registry>/biz-ecosystem-logic-proxy:<tag> .
   docker push <registry>/biz-ecosystem-logic-proxy:<tag>
   ```

(frontend-themes)=
### Themes

The frontend includes a theming system to adapt the marketplace's appearance, branding, and navigation. Each theme
defines:

- **Visual styles**: colors and other CSS properties.
- **Assets**: logos, background images, and other graphics.
- **Navigation**: links in the header and footer.
- **Component behavior**: options such as the sections shown in the home page.
- **Text and labels**: theme-specific translations.

The supplied themes are `BAE`, the default green theme, and `DOME`. Themes are compiled into the frontend bundle; the
theme used is selected at runtime.

(selecting-the-theme)=
#### Selecting the theme

Set `BAE_LP_THEME` in the Logic Proxy to the theme name. The proxy returns it as `theme` in `/config`, and the frontend
applies the registered theme whose `name` matches it, ignoring case. If no theme matches, or the variable is not set,
the default theme is applied.

When `BAE_LP_THEME` is set and the proxy container runs its static collection step (`COLLECT=True`, the default), the
proxy also expects a `themes/<theme-name>` directory, used by the legacy portal, and exits if it is missing. Mount a
directory, which can be empty, at that path, or set `COLLECT=False`:

```yaml
proxy:
  image: <registry>/biz-ecosystem-logic-proxy:<tag>
  volumes:
    - ./proxy-themes/galaxy:/opt/business-ecosystem-logic-proxy/themes/galaxy
  environment:
    - BAE_LP_THEME=galaxy
```

#### Creating a theme

The theme system is based on the frontend's `ThemeService`. At startup, it loads the theme selected by the proxy, adds a
`theme-<name>` CSS class to the `<body>` element, and exposes the theme configuration to the components. To add a theme,
for example one called *Galaxy*:

1. Create a SCSS file in `src/app/themes/`, such as `galaxy.theme.scss`, that overrides the color variables for the
   `body.theme-galaxy` selector. Colors are given as RGB components:

   ```scss
   body.theme-galaxy {
     --theme-primary-50: 138 43 226;
     --theme-primary-100: 75 0 130;
     --theme-secondary-50: 230 230 250;
     --theme-secondary-100: 44 0 76;
   }
   ```

2. Create the theme configuration, such as `src/app/themes/galaxy.theme.ts`. Its `name` must match the CSS class, and
   it defines the assets, the header and footer links, and the component options. Link labels are translation keys:

   ```ts
   import { NavLink, ThemeConfig } from '../theme.interfaces';

   const galaxyHeaderLinks: NavLink[] = [
     { label: 'HEADER._home', url: '/', isRouterLink: true },
     {
       label: 'HEADER._starmaps',
       id: 'starmapsDropdown',
       children: [
         { label: 'HEADER._browse_maps', url: '/search', isRouterLink: true },
         { label: 'HEADER._about_maps', url: '/about-starmaps', isRouterLink: true }
       ]
     }
   ];

   export const GALAXY_THEME_CONFIG: ThemeConfig = {
     name: 'Galaxy',
     displayName: 'Galaxy Interstellar Marketplace',
     assets: {
       logoUrl: 'assets/themes/galaxy/galaxy-logo.svg',
       jumboBgUrl: 'assets/themes/galaxy/stars-background.png',
       cardDefaultBgUrl: 'assets/themes/galaxy/nebula-background.png'
     },
     links: {
       headerLinks: galaxyHeaderLinks
     },
     dashboard: {
       showFeaturedOfferings: true,
       showPlatformBenefits: false
     }
   };
   ```

3. Register the theme:
   - import the SCSS file in `src/styles.css`, after the supplied themes;
   - import the configuration in `src/app/themes/index.ts` and add it to the `AVAILABLE_THEMES` array.
4. Add the theme assets under `src/assets/themes/galaxy/`.
5. Add the translations of the new labels in `src/assets/i18n/themes/`, with one file per language, such as
   `en-galaxy.json` and `es-galaxy.json`.
6. [Build the Logic Proxy image](#building-the-logic-proxy-image-with-the-frontend) with the new frontend, and set
   `BAE_LP_THEME=galaxy`.

Components access the theme configuration through the `currentTheme$` observable of `ThemeService`. See the
[frontend repository](https://github.com/Ficodes/BAE-Frontend#application-theming-system) for details.

## Configuring the TMF APIs

The API implementation is [FIWARE TMForum API](https://github.com/FIWARE/tmforum-api). Its single repository contains
Micronaut services backed by an NGSI-LD broker, with individual API modules and an all-in-one application.
The marketplace uses the 2.x releases; see the [component versions](installation-administration-guide.md#component-versions).
They are built on Micronaut 5 and Java 25; the published images include their own Java runtime. The repository contains the [OpenAPI specifications](https://github.com/FIWARE/tmforum-api/tree/main/api/tm-forum)
and module-specific extensions alongside the implementation.

Configure each deployed module through its `src/main/resources/application.yaml`, an external configuration file, or
environment variables. Micronaut maps each property to an environment variable in upper case with `_` as separator;
for example, `general.serverHost` is `GENERAL_SERVER_HOST`. The [installation instructions](installation-administration-guide.md#installation-with-docker-compose)
cover building and starting the services.

### General settings

| Property | Environment variable | Default | Purpose |
| --- | --- | --- | --- |
| `micronaut.server.port` | `MICRONAUT_SERVER_PORT` | `8632` | HTTP listening port. |
| `micronaut.http.services.ngsi.url` | `MICRONAUT_HTTP_SERVICES_NGSI_URL` | `http://localhost:1026` | NGSI-LD broker base URL. |
| `micronaut.http.services.ngsi.path` | `MICRONAUT_HTTP_SERVICES_NGSI_PATH` | `ngsi-ld/v1` | Broker API path. |
| `micronaut.http.services.ngsi.read-timeout` | `MICRONAUT_HTTP_SERVICES_NGSI_READ_TIMEOUT` | `30s` | Timeout of the requests to the broker. Always include the unit, such as `30s` or `2m`; a value without unit, such as `30`, silently disables the timeout. |
| `general.contextUrl` | `GENERAL_CONTEXT_URL` | NGSI-LD core context | JSON-LD context URL used by the API. |
| `general.serverHost` | `GENERAL_SERVER_HOST` | `http://localhost:8632` | Origin of the API reachable by the broker, used for subscription callbacks. Its host is also treated as local when validating references. |
| `general.basepath` | `GENERAL_BASEPATH` | `/` | Base path of an individually deployed module. |
| `general.tenant` | `GENERAL_TENANT` | None | Optional NGSI-LD tenant. |
| `apiExtension.enabled` | `API_EXTENSION_ENABLED` | Required | Customer billing extension. See [Customer billing extensions](#customer-billing-extensions). |
| `logger.levels.ROOT` | `LOGGER_LEVELS_ROOT` | `WARN` | Log level. |
| `endpoints.health.enabled`, `micronaut.metrics.enabled` | `ENDPOINTS_HEALTH_ENABLED`, `MICRONAUT_METRICS_ENABLED` | `true` | Health and Prometheus metrics endpoints. |

Micronaut loads additional configuration files through `MICRONAUT_CONFIG_FILES` and selects profiles through
`MICRONAUT_ENVIRONMENTS`. See the [Micronaut configuration documentation](https://docs.micronaut.io/latest/guide/#propertySource)
for property binding and configuration-file precedence.

### Broker profiles

Select the profile of the NGSI-LD broker, together with a cache profile, in `MICRONAUT_ENVIRONMENTS`:

| Profile | Purpose |
| --- | --- |
| `scorpio` | Query syntax of Scorpio. It also enables `general.replaceOnUpdate`, which Scorpio 6 requires to update list attributes correctly. For Scorpio versions earlier than 6.0.0, set `GENERAL_REPLACE_ON_UPDATE=false`. |
| `orion-ld` | Query syntax of Orion-LD. |
| `in-memory` | Local caches of entities and subscriptions in each instance. |
| `redis` | Caches in Redis, shared by several instances. Set its address with `REDIS_URI`. |

The query syntax used with the broker can be adjusted with these properties:

| Property | Environment variable | Purpose |
| --- | --- | --- |
| `general.ngsildOrQueryValue` | `GENERAL_NGSILD_OR_QUERY_VALUE` | Separator for alternative values of an attribute in broker queries. |
| `general.ngsildOrQueryKey` | `GENERAL_NGSILD_OR_QUERY_KEY` | Separator for alternative attributes in broker queries. |
| `general.encloseQuery` | `GENERAL_ENCLOSE_QUERY` | Encloses the alternatives in brackets. |
| `general.includeAttributeInList` | `GENERAL_INCLUDE_ATTRIBUTE_IN_LIST` | Repeats the attribute name for each alternative value of a query, instead of listing only the values. |
| `general.replaceOnUpdate` | `GENERAL_REPLACE_ON_UPDATE` | Replaces each updated attribute as a whole, instead of appending it. |
| `general.countHeader` | `GENERAL_COUNT_HEADER` | Broker header with the total number of results, used for pagination. Default: `NGSILD-Results-Count`. |

The marketplace's integration tests run the all-in-one API with Scorpio 6 and the following configuration:

```yaml
services:
  tmf:
    image: quay.io/fiware/tmforum-all-in-one:2.2.1
    environment:
      MICRONAUT_SERVER_PORT: 8632
      MICRONAUT_ENVIRONMENTS: scorpio,in-memory
      MICRONAUT_HTTP_SERVICES_NGSI_URL: http://scorpio:9090
      MICRONAUT_HTTP_SERVICES_NGSI_PATH: ngsi-ld/v1
      MICRONAUT_HTTP_SERVICES_NGSI_READ_TIMEOUT: 30s
      GENERAL_SERVER_HOST: http://tmf:8632
      GENERAL_NGSILD_OR_QUERY_VALUE: "|"
      GENERAL_NGSILD_OR_QUERY_KEY: "|"
      GENERAL_INCLUDE_ATTRIBUTE_IN_LIST: "true"
      GENERAL_ENCLOSE_QUERY: "true"
      API_EXTENSION_ENABLED: "true"
```

For an individually deployed module, set the base path as well. For example, a Product Catalog API with Orion-LD:

```yaml
micronaut:
  server:
    port: 8632
  http:
    services:
      ngsi:
        url: http://orion-ld:1026
        path: ngsi-ld/v1
        read-timeout: 30s
general:
  contextUrl: https://uri.etsi.org/ngsi-ld/v1/ngsi-ld-core-context.jsonld
  serverHost: http://product-catalog:8632
  basepath: /tmf-api/productCatalogManagement/v4
```

### API base paths

The all-in-one application defines an explicit base path for each API. The paths used by the marketplace are:

| API | All-in-one base path |
| --- | --- |
| Product Catalog Management | `/tmf-api/productCatalogManagement/v4` |
| Party Management | `/tmf-api/party/v4` |
| Product Ordering Management | `/tmf-api/productOrderingManagement/v4` |
| Product Inventory | `/tmf-api/productInventory/v4` |
| Resource Catalog | `/tmf-api/resourceCatalog/v4` |
| Service Catalog | `/tmf-api/serviceCatalogManagement/v4` |
| Resource Inventory | `/tmf-api/resourceInventoryManagement/v4` |
| Service Inventory | `/tmf-api/serviceInventory/v4` |
| Account Management | `/tmf-api/accountManagement/v4` |
| Customer Bill Management | `/tmf-api/customerBillManagement/v4` |
| Customer Management | `/tmf-api/customerManagement/v4` |
| Usage Management | `/tmf-api/usageManagement/v4` |
| Quote | `/tmf-api/quote/v4` |
| Document Management | `/tmf-api/documentManagement/v4` |

The all-in-one application also includes the Agreement, Party Role, Resource Function Activation, Resource Ordering,
Service Ordering, and Software Management APIs. For an individually deployed module, `api.<module>.basepath` reads
`general.basepath`, defaulting to `/`. Use the configured paths in the proxy's endpoint `_PATH` settings and the
Charging Backend's service URLs.

The API's subscription callback origin, broker URL, and configured JSON-LD context must be reachable from the components
that use them. Configure the broker's own persistence in the broker deployment.

### References to other deployments

The APIs validate that the entities referenced in a request exist. In a federated deployment, where entities
reference those of another TM Forum deployment, list the trusted hosts so that their references are accepted:

| Property | Environment variable | Default | Purpose |
| --- | --- | --- | --- |
| `references.external-hosts` | `REFERENCES_EXTERNAL_HOSTS` | Empty | Comma-separated host names, without scheme or port, whose references are accepted without validation. With an empty list, every reference is validated locally. |
| `references.local-hosts` | `REFERENCES_LOCAL_HOSTS` | Empty | Other host names of this deployment, such as its public host behind an ingress. They are always treated as local. |
| `mapping.strictRelationships` | `MAPPING_STRICT_RELATIONSHIPS` | `false` | When `true`, reading an entity that references a missing entity fails. With `false`, the reference is returned with its ID only. |

Reference IDs must be absolute URIs; other IDs are rejected with HTTP 400.

### Extension schemas

Entities extended with `@schemaLocation`, such as the marketplace's related-party, price-component, and data space
extensions, are validated against the referenced JSON Schema, which must be reachable from the API. Downloaded schemas
are cached:

| Property | Default | Purpose |
| --- | --- | --- |
| `general.schema-cache.enabled` | `true` | Enables the cache. |
| `general.schema-cache.time-to-live` | `30m` | Time before a schema is downloaded again. `0s` disables the cache. |
| `general.schema-cache.max-size` | `100` | Maximum number of cached schemas. |

### API browser

The `quay.io/fiware/tmforum-ui` image provides an optional read-only web browser of the all-in-one APIs. Run it next to
the API with `TMF_ENDPOINT` set to the API address, for example `http://tmf:8632`; it listens on port `8080`. Do not
expose it publicly, since it shows all the entities stored in the APIs.

### Upgrading from 1.x releases

Entities stored by the 1.x releases are read without migration. When upgrading:

- Review the configuration overrides: the broker timeout key is `micronaut.http.services.ngsi.read-timeout` and needs
  a unit; `micronaut.http.services.read-timeout` is not used; the date serialization key is now
  `jackson.date-time-features.write-dates-as-timestamps`.
- With Scorpio 6, use the `scorpio` profile, which enables `replaceOnUpdate`.
- A `POST` with an empty list no longer stores the attribute, so the entity is returned without it.
- Running the JARs outside the images requires Java 25.

See the [release notes](https://github.com/FIWARE/tmforum-api/tree/main/release-notes) of the repository for details.

### Customer billing extensions

For billing integrations that create or update applied customer billing rates, enable `apiExtension.enabled` in the
Customer Bill Management service. Its configuration, and the all-in-one configuration, read this value from
`API_EXTENSION_ENABLED`:

```bash
export API_EXTENSION_ENABLED=true
```

Set the variable to `false` for deployments using the standard customer-billing controllers.

### Document attachments

The Document Management API can store attachment content in an S3-compatible service. Configure its `s3` properties
in the module or all-in-one configuration:

| Property | Purpose |
| --- | --- |
| `s3.enabled` | Set to `true` to enable attachment storage. The supplied default is `false`. |
| `s3.endpoint` | Object-storage endpoint URL. |
| `s3.accessKey` | Storage access key. |
| `s3.secretKey` | Storage secret key. |
| `s3.bucket` | Attachment bucket name. |
| `s3.maxContentSize` | Maximum inline attachment size in bytes. Default: `10485760` (10 MiB). |
| `s3.region` | Region required by the selected storage provider. |

Document attachments and Charging Backend assets have their own storage configuration. Align the attachment size with
the frontend and ingress limits for document-upload workflows.

## Enabling Production

Deploy a Logic Proxy image that includes the frontend built with its production configuration, which is the default of
`npm run build`; see [Building the Logic Proxy image with the frontend](#building-the-logic-proxy-image-with-the-frontend).
Route the public marketplace address to the Logic Proxy, which serves both the frontend and the APIs.

Use a production startup command for the proxy that sets the environment immediately before starting the server:

```bash
NODE_ENV=production node server.js
```

Configure that command in the container's startup configuration when deploying the proxy in a container.

In the Charging Backend's `src/settings.py`, configure production values for `DEBUG`, `ALLOWED_HOSTS`, and `SECRET_KEY`:

```python
DEBUG = False
ALLOWED_HOSTS = ["marketplace.example.org", "charging"]
SECRET_KEY = "<deployment-secret-key>"
```

Keep MongoDB storage persistent for both the proxy and Charging Backend, and persist the search engine's Elasticsearch
data. When using local billing, run the cron service with the selected schedule. Configure the public URLs and the
internal service endpoints for the addresses used by the browser and by each service.
