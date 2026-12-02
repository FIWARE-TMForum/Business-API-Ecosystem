# Plugins Guide

Plugins extend the Business API Ecosystem with new types of services and resources. A plugin defines:

- the **metadata** that providers fill in when they create a service or resource specification of that type;
- whether the specification needs an uploaded **file**, and which media types are accepted;
- Python **handlers** that the Charging Backend runs during the life cycle of specifications, products, offerings, and
  purchased services or resources. Handlers can validate data, provision access for a buyer, react to renewals and
  terminations, and collect usage information.

Each installed plugin is published as a category in the Service Catalog (service plugins) or the Resource Catalog
(resource plugins). A specification uses a plugin by referencing that category in its **Service Type** or
**Resource Type** characteristic.

This guide is divided into three parts:

- [Developing plugins](#developing-plugins): the package structure, the `package.json` manifest, and the plugin class
  and its handlers.
- [Managing plugins](#managing-plugins): installing, upgrading, downgrading, and removing plugins.
- [Plugin metadata in service and resource forms](#plugin-metadata-in-service-and-resource-forms): how providers see
  and complete the information defined by a plugin.

The examples use two plugins: *Managed API Access*, a service plugin that collects the details of an API, and
*Dataset Package*, a resource plugin that requires a data file.

(developing-plugins)=
## Developing plugins

### Package structure

A plugin is distributed as a ZIP package with:

- a `package.json` manifest at the root of the archive;
- the Python modules that implement the plugin. The manifest's `module` field identifies the main class.

For example:

```text
managed-api-access-1.1.zip
├── package.json
└── managed_api.py
```

The package is extracted into its own directory in the Charging Backend, so modules can be organized in subdirectories
and import each other using paths relative to the root of the package. Third-party Python dependencies are not
installed with the plugin; they must already be available in the Charging Backend environment.

The Charging Backend rejects archives that do not contain a root `package.json`, that contain absolute paths or paths
outside the installation directory, or that exceed the configured limits:

| Limit | Environment variable | Default |
| --- | --- | --- |
| Uploaded package size (web and API installation) | `BAE_CB_MAX_UPLOAD_SIZE` | 52428800 (50 MiB) |
| Total size of the extracted files | `BAE_CB_PLUGIN_EXPANDED_MAX_BYTES` | 104857600 (100 MiB) |
| Number of entries in the archive | `BAE_CB_PLUGIN_ARCHIVE_MAX_ENTRIES` | 1000 |

### The `package.json` manifest

| Field | Required | Description |
| --- | --- | --- |
| `name` | Yes | Name of the service or resource type, shown to providers. It can contain letters, digits, underscores, spaces, and hyphens. The plugin ID is derived from it in lowercase, with spaces replaced by hyphens; for example, `Managed API Access` becomes `managed-api-access`. |
| `type` | Yes | `service` or `resource`. A plugin's type cannot change in later versions. |
| `author` | Yes | Author of the plugin. |
| `version` | Yes | Version made of numbers separated by dots, such as `1`, `1.1`, or `2.0.3`. |
| `module` | Yes | Main class, as `<module path>.<class name>` relative to the root of the package; for example, `managed_api.ManagedApiPlugin`. |
| `requires_file` | Yes | Boolean. When `true`, providers must upload a file when they create a specification of this type. |
| `media_types` | No | List of media types accepted for the file, such as `["application/zip", "text/csv"]`. An empty list accepts any type. |
| `form` | No | Metadata fields that providers fill in. See [Form fields](#form-fields). |
| `form_order` | No | List with the order in which the form fields are shown. If present, it must contain every key of `form`. |
| `pull_accounting` | No | Boolean, `false` by default. Set it to `true` when the Charging Backend must query the plugin for usage records. See [Usage accounting](#usage-accounting). |
| `overrides` | No | List of `NAME`, `VERSION`, or `OPEN`. The values are validated and stored for compatibility, but the current version does not use them. |

The manifest of the *Managed API Access* example is:

```json
{
  "name": "Managed API Access",
  "type": "service",
  "author": "Atlas Cloud Services",
  "version": "1.1",
  "module": "managed_api.ManagedApiPlugin",
  "requires_file": false,
  "media_types": [],
  "pull_accounting": false,
  "form_order": ["endpoint", "region", "auth_type", "usage_notes", "monitoring"],
  "form": {
    "endpoint": {
      "type": "text",
      "label": "API endpoint",
      "placeholder": "https://api.example.eu/v1",
      "mandatory": true
    },
    "region": {
      "type": "select",
      "label": "Hosting region",
      "mandatory": true,
      "default": "eu-west",
      "options": [
        {"text": "EU West", "value": "eu-west"},
        {"text": "EU Central", "value": "eu-central"}
      ]
    },
    "auth_type": {
      "type": "select",
      "label": "Authentication",
      "mandatory": true,
      "options": [
        {"text": "OAuth 2.0", "value": "oauth2"},
        {"text": "API key", "value": "api-key"}
      ]
    },
    "usage_notes": {
      "type": "textarea",
      "label": "Usage notes",
      "placeholder": "Limits or conditions shown to the provider's operators"
    },
    "monitoring": {
      "type": "checkbox",
      "label": "Enable monitoring",
      "default": true
    }
  }
}
```

The *Dataset Package* example requires a file:

```json
{
  "name": "Dataset Package",
  "type": "resource",
  "author": "Atlas Cloud Services",
  "version": "1.0",
  "module": "dataset.DatasetPlugin",
  "requires_file": true,
  "media_types": ["application/zip", "text/csv"],
  "form_order": ["license", "records"],
  "form": {
    "license": {
      "type": "select",
      "label": "License",
      "mandatory": true,
      "options": [
        {"text": "CC BY 4.0", "value": "cc-by-4.0"},
        {"text": "Proprietary", "value": "proprietary"}
      ]
    },
    "records": {
      "type": "text",
      "label": "Number of records",
      "placeholder": "e.g. 125000"
    }
  }
}
```

(form-fields)=
### Form fields

Each key of `form` defines a field. The key is the characteristic name under which the value is stored in the
specification. It can contain letters, digits, underscores, spaces, and hyphens. The names `File`, `Service Type`, and
`Resource Type` are reserved.

| Attribute | Field types | Description |
| --- | --- | --- |
| `type` | All | `text`, `textarea`, `select`, or `checkbox`. |
| `label` | All | Label shown in the form. The key is shown when no label is provided. |
| `mandatory` | All | Boolean. Providers must provide a value. |
| `default` | All | Initial value: a string, or a Boolean for `checkbox`. |
| `placeholder` | `text`, `textarea` | Hint shown in the empty field. |
| `options` | `select` | Required, nonempty list of `{"text": "...", "value": "..."}` entries. `text` is shown to the provider and `value` is stored. |

When a specification is created or updated, the Charging Backend checks that:

- every mandatory field is present;
- `checkbox` values are Booleans and the other values are strings;
- `select` values match one of the configured option values (case-insensitively);
- the `File` characteristic references a file uploaded by the same provider with one of the accepted media types, when
  the plugin requires a file.

### The plugin class

The main class extends `ServicePlugin` for service plugins or `ResourcePlugin` for resource plugins:

```python
from wstore.asset_manager.resource_plugins.plugin import ServicePlugin, ResourcePlugin
from wstore.asset_manager.resource_plugins.plugin_error import PluginError
```

All handlers are optional; the base classes implement them as no-ops. Override only the handlers your plugin needs.
The main class of the *Managed API Access* example validates the endpoint and records access changes:

```python
from logging import getLogger
from urllib.parse import urlparse

from wstore.asset_manager.resource_plugins.plugin import ServicePlugin
from wstore.asset_manager.resource_plugins.plugin_error import PluginError

logger = getLogger("wstore.default_logger")


def _characteristic(service_spec, name):
    for characteristic in service_spec.get("specCharacteristic", []):
        if characteristic.get("name") == name:
            values = characteristic.get("characteristicValueSpecification") or [{}]
            return values[0].get("value")
    return None


class ManagedApiPlugin(ServicePlugin):
    def on_pre_service_spec_creation(self, provider, service_spec):
        endpoint = _characteristic(service_spec, "endpoint")
        if urlparse(str(endpoint)).scheme != "https":
            raise PluginError("The API endpoint must be an https URL")

    on_pre_service_spec_update = on_pre_service_spec_creation

    def on_service_activation(self, provider, buyer, service, product, order, contract=None):
        # Grant the buyer access to the API. Raise an exception if it fails,
        # so that the product is not marked as active.
        logger.info("Granting %s access to service %s", buyer.name, service["id"])

    def on_service_termination(self, provider, buyer, service, product, order, contract=None):
        logger.info("Revoking %s access to service %s", buyer.name, service["id"])
```

To reject an operation, raise `PluginError` with a message for the provider. The Logic Proxy then rejects the
request with HTTP 422 and the message `Plugin Error: <your message>`; with the example above, creating a specification
with an `http://` endpoint fails with `Plugin Error: The API endpoint must be an https URL`. Other exceptions are
reported as server errors.

### Handlers

The Logic Proxy calls the Charging Backend when specifications, products, and offerings are written to the TM Forum
APIs, and the Charging Backend calls the handlers of the plugins involved. Handlers are only called for
specifications and instances whose type characteristic references an installed plugin.

*Pre* handlers run before the write and can reject it. They run before the Charging Backend validates the form fields
and the file, so they receive the proposed document as submitted. *Post* handlers run after the TM Forum API has stored
the document and receive the stored document, including its `id`. An error in a post handler is reported, but it does
not undo the write. Neither phase is retried automatically.

#### Specification handlers

Service plugins implement the `service` variants and resource plugins the `resource` variants:

| Handler | When it runs |
| --- | --- |
| `on_pre_service_spec_creation(provider, service_spec)`<br>`on_pre_resource_spec_creation(provider, resource_spec)` | Before a specification of the plugin's type is created. |
| `on_post_service_spec_creation(provider, service_spec)`<br>`on_post_resource_spec_creation(provider, resource_spec)` | After the specification is created. |
| `on_pre_service_spec_update(provider, service_spec)`<br>`on_pre_resource_spec_update(provider, resource_spec)` | Before a specification is updated, for example when it is edited or its status changes. |
| `on_post_service_spec_update(provider, service_spec)`<br>`on_post_resource_spec_update(provider, resource_spec)` | After the specification is updated. |

The base classes also define `on_pre_*_spec_upgrade` and `on_post_*_spec_upgrade`. They are reserved for specification
version upgrades, which are not supported yet, and are not called.

#### Product specification and offering handlers

These handlers run for each service or resource specification of the plugin's type that is directly included in the
product specification. Both plugin classes use the same names; the second argument is the service or resource
specification.

| Handler | When it runs |
| --- | --- |
| `on_pre_product_spec_creation(provider, spec, product_spec)` | Before a product specification is created. |
| `on_post_product_spec_creation(provider, spec, product_spec)` | After the product specification is created. |
| `on_pre_product_spec_update(provider, spec, product_spec)` | Before a product specification is updated. |
| `on_post_product_spec_update(provider, spec, product_spec)` | After the product specification is updated. |
| `on_pre_product_offering_creation(provider, spec, product_spec, product_offering)` | Before an offering is created, after its pricing has been validated. |
| `on_post_product_offering_creation(provider, spec, product_spec, product_offering)` | After the offering is created. |
| `on_pre_product_offering_update(provider, spec, product_spec, product_offering)` | Before an offering is updated, after its pricing has been validated. |
| `on_post_product_offering_update(provider, spec, product_spec, product_offering)` | After the offering is updated. |

#### Purchased service and resource handlers

These handlers run for the services and resources that realize a purchased product in the inventory:

| Handler | When it runs | Effect of an error |
| --- | --- | --- |
| `on_service_activation(provider, buyer, service, product, order, contract=None)`<br>`on_resource_activation(provider, buyer, resource, product, order, contract=None)` | When an order with automatic procurement is completed, for new purchases (`add`) and for modifications (`modify`), before the product is set to active. | The product is not activated and the order item is not completed. Raise an exception when provisioning fails. |
| `on_service_renewal(provider, buyer, service, product, order, contract=None, *, customer_bill_id)`<br>`on_resource_renewal(...)` | When a recurring bill of the product is settled. | Logged; the bill is processed anyway. |
| `on_service_termination(provider, buyer, service, product, order, contract=None)`<br>`on_resource_termination(...)` | When the product is terminated, before the inventory is updated. | Logged; the termination continues. |
| `on_usage_refresh(provider, buyer, service, product, order, contract=None)` | When usage is collected for plugins with `pull_accounting`. See [Usage accounting](#usage-accounting). | The product is skipped in that billing run. |

Activation handlers are not called for orders with manual procurement. They receive the updated product for both
purchases and modifications; check the `action` of the order item to distinguish them, and apply a modification to
the existing provisioning instead of creating it again.

Renewal and termination notifications can be delivered more than once, for example when an operation is recovered.
Make handlers safe to repeat; renewal handlers can use `customer_bill_id` to detect a bill that was already processed.
Earlier successful handlers are not rolled back when a later one fails.

#### Handler arguments

| Argument | Content |
| --- | --- |
| `provider` | Organization model of the provider. In specification, product, and offering handlers, it is the organization of the user's current session. Useful fields are `name`, `actor_id` (party ID), `idp`, and `issuerDid`. |
| `buyer` | Organization model of the customer, with the same fields. |
| `service_spec`, `resource_spec`, `spec` | Service or resource specification document, in TM Forum JSON format. Form values are in `specCharacteristic` (services) or `resourceSpecCharacteristic` (resources). |
| `product_spec`, `product_offering` | Product specification and product offering documents, in TM Forum JSON format. |
| `service`, `resource` | Service or resource inventory instance that realizes the purchased product. |
| `product` | Inventory product document. |
| `order` | Product order document. In accounting handlers, it is the Charging Backend's local order. |
| `contract` | Charging Backend contract of the order item, when available; otherwise `None`. |
| `customer_bill_id` | ID of the settled CustomerBill that triggered the renewal. |

#### Accessing the uploaded file

For plugins with `requires_file`, the `File` characteristic contains the ID of a file uploaded to the Charging Backend.
A handler can read the stored file through the `Resource` model:

```python
from bson import ObjectId
from wstore.asset_manager.models import Resource

resource = Resource.objects.get(pk=ObjectId(file_id))
path, media_type = resource.resource_path, resource.content_type
```

(usage-accounting)=
### Usage accounting

Products with usage-based prices are charged with the usage records stored in the TM Forum Usage API. When a service
cannot push its usage, set `"pull_accounting": true` so that the Charging Backend queries the plugin. The plugin class
must then implement both methods below. If `pull_accounting` is `false`, the class must implement neither; otherwise,
the package is rejected.

- `get_usage_specs()`: returns the metrics the plugin can measure, as a list of objects with `name` and `description`.
  It is declarative: it does not create usage specifications. Providers create their own usage specifications and
  link them to usage prices.
- `get_pending_accounting(instance, contract, order)`: returns the usage records not yet reported for a purchased
  service or resource, as a list of `date`, `unit`, and `value` entries:

  ```python
  [{"date": "2026-11-01T12:00:00Z", "unit": "api call", "value": 130}]
  ```

For each record, `date` is an ISO 8601 date, `value` is a nonnegative number or numeric string, and `unit` must match
the unit of measure of a usage price of the purchased product. The usage specification of that price must declare a
characteristic with the same name. If several purchased usage specifications use the same unit, the record must also
include `usageSpecId`. The Charging Backend creates one usage document per record.

Usage is collected:

- every day by the `accounting_scheduler` command, which the Charging Backend schedules at midnight when it uses the
  local billing engine (`BAE_CB_BILLING_ENGINE=local`);
- before a billing period of a usage price is billed;
- on demand, with a `POST /charging/api/orderManagement/accounting/refresh/` request with body
  `{"productId": "<inventory product id>"}`.

Return only pending records: records returned twice are stored twice. Keep the default implementation of
`on_usage_refresh`, which calls `get_pending_accounting` and stores the records.

### Example plugins

The Charging Backend repository includes logging plugins in `examples/plugins` that implement every handler and log the
arguments they receive, together with a `build.py` script that creates their ZIP packages. They are a convenient
starting point and help check which handlers run for each operation.

### Updating plugins from earlier versions

The plugin interface replaced the former product-level asset plugins. Plugins written for earlier versions of the
Business API Ecosystem must be adapted and installed again:

- Extend `ServicePlugin` or `ResourcePlugin` instead of `Plugin`, and add `type` and `requires_file` to the manifest.
  The former `formats` field is no longer used.
- Move validation from `on_pre_product_spec_validation`, `on_post_product_spec_validation`,
  `on_pre_product_offering_validation`, and `on_post_product_offering_validation` to the `*_creation` and `*_update`
  handlers.
- Move the logic of `on_product_acquisition` and `on_product_suspension` to the activation and termination handlers.
- Implement `get_pending_accounting` with the new arguments; usage specifications are no longer created by plugins.

(managing-plugins)=
## Managing plugins

Plugins are managed in the Charging Backend. Only marketplace administrators can install and remove them.
Installing, upgrading, and removing a plugin takes effect immediately; the Charging Backend does not need to be
restarted.

### From the web interface

Marketplace administrators can install, upgrade, and remove plugins in **Administration → Plugins**. See
[Plugins](admin-guide.md#admin-plugins) in the Administrator Guide.

### From the command line

The Charging Backend provides management commands. Run them from the `src` directory of the Charging Backend, with the
Python environment where it is installed:

| Command | Description |
| --- | --- |
| `python manage.py loadplugin <package.zip>` | Installs a plugin, or upgrades it if the package has a newer version. Prints the plugin ID. |
| `python manage.py listplugins` | Lists the installed plugins with their name, type, and ID. |
| `python manage.py removeplugin <plugin-id>` | Removes a plugin. |
| `python manage.py downgradeplugin <plugin-id> [<version>]` | Returns a plugin to a previously installed version. Without a version, it returns to the previous one. |
| `python manage.py syncplugincategories` | Creates the missing catalog categories of the installed plugins and prints the category of each one. |

With the Docker image, copy the package into the container, or into the host directory mounted as
`/opt/business-ecosystem-charging-backend/src/plugins`, and run the command inside the container. The current image
installs the Charging Backend with `python3.9`:

```console
$ docker cp managed-api-access-1.1.zip <charging-container>:/opt/business-ecosystem-charging-backend/src/plugins/
$ docker exec -w /opt/business-ecosystem-charging-backend/src <charging-container> \
    python3.9 manage.py loadplugin plugins/managed-api-access-1.1.zip
Your plugin has been loaded with id: managed-api-access
$ docker exec -w /opt/business-ecosystem-charging-backend/src <charging-container> \
    python3.9 manage.py listplugins
Name: Managed API Access type: service id: managed-api-access
Name: Dataset Package type: resource id: dataset-package
```

Installed plugins are stored in `/opt/business-ecosystem-charging-backend/src/wstore/asset_manager/resource_plugins/plugins`.
Mount this directory as persistent storage, shared by all Charging Backend replicas.

### From the API

The web interface uses the following Charging Backend endpoints, available through the Logic Proxy:

| Request | Description |
| --- | --- |
| `GET /charging/api/assetManagement/assetTypes` | Lists the installed plugins. Add `?type=service` or `?type=resource` to filter them. Available to any authenticated user. |
| `GET /charging/api/assetManagement/assetTypes/<plugin-id>` | Returns a plugin's metadata, including its `categoryId`, `form`, `formOrder`, `requiresFile`, and `mediaTypes`. |
| `POST /charging/api/assetManagement/assetTypes/installJob` | Installs or upgrades a plugin. Send the ZIP package as the `file` part of a `multipart/form-data` request. Administrators only. |
| `DELETE /charging/api/assetManagement/assetTypes/<plugin-id>` | Removes a plugin and returns HTTP 204. Administrators only. |

### Versions, upgrades, and removal

- Installing a package of an installed plugin upgrades it only if the package has a newer version; the same or an
  older version is rejected. The plugin keeps its ID, type, and catalog category, so existing specifications keep
  working with the new version.
- Previous versions are kept, so `downgradeplugin` can return to them. Downgrades are only available from the command
  line.
- A plugin cannot be removed while service or resource specifications, or inventory instances, reference its category.
  Removing a plugin deletes its category and its installed files; it does not remove usage specifications.
- Only one installation, upgrade, downgrade, or removal can run at a time, whether it is started from the web
  interface, the API, or the command line. A concurrent request is rejected and can be retried later.
- If an installation or removal is interrupted, for example by a timeout, list the installed plugins before trying
  again.

(plugin-metadata-in-service-and-resource-forms)=
## Plugin metadata in service and resource forms

Providers create service and resource specifications in **My Offerings → Services** or **Resources**. The installed
plugins of each type appear in the **Service type** or **Resource type** list of the **General Info** step. The default
option, **No service type** or **No resource type**, creates an ordinary specification that does not use a plugin.
Plugins without a catalog category are shown as unavailable and cannot be selected; run `syncplugincategories` to
create the missing categories.

![General Info step of a new service specification with the Managed API Access service type selected](images/plugin/plugin-service-type.png)

When a type is selected, the form adds a **Service details** or **Resource details** step between **General Info** and
**Configuration options**. The step shows the plugin's name and its fields, in the `form_order` order. Fields not
included in `form_order` are shown after the listed ones.

![Service details step with the fields of the Managed API Access plugin, and a validation message on the mandatory API endpoint field](images/plugin/plugin-service-details-empty.png)

The manifest attributes are shown as follows:

| Manifest | Form |
| --- | --- |
| `label` | Field label. The field key is shown when there is no label. |
| `mandatory: true` | A red asterisk after the label. **Save and continue** stays disabled until all mandatory fields are completed, and an empty mandatory field shows *Enter a valid value for this field.* |
| `default` | Initial value of the field. In the example, **Hosting region** starts as *EU West* and **Enable monitoring** is checked. |
| `placeholder` | Hint in an empty text field, such as `https://api.example.eu/v1`. |
| `type: select` | A list with the `text` of each option, preceded by *Select an option*. |
| `type: checkbox` | A checkbox with the label next to it. |
| `type: textarea` | A multiline text field. |

![Service details step completed](images/plugin/plugin-service-details.png)

When the plugin requires a file, the details step starts with a **Service file** or **Resource file** field and lists
the accepted file types from `media_types`. The browser only offers files of those types. The file is uploaded to the
Charging Backend when the specification is saved.

![Resource details step of the Dataset Package plugin with the Resource file field, the accepted types, and the plugin fields](images/plugin/plugin-resource-details.png)

The **Configuration options** step does not show the plugin fields; it is used for the configurable characteristics of
the specification, as in an ordinary specification.

![Configuration options step after completing the plugin details](images/plugin/plugin-service-config.png)

When the specification is saved, the Logic Proxy calls the plugin's creation handlers and the Charging Backend
validates the values. If a handler raises `PluginError`, the specification is not created and the save fails with the
plugin's message. Once saved, the provider can keep it as a draft or validate it:

![Dialog to save the specification as a draft or validate it](images/plugin/plugin-spec-save-dialog.png)

### How the metadata is stored

The plugin information is stored as characteristics of the specification:

- **Service Type** or **Resource Type**, with the ID of the plugin's catalog category;
- **File**, with the ID of the uploaded file, when the plugin requires one;
- one characteristic per completed form field, named after the field key. Empty optional fields are not stored.

For example, the service specification created above contains:

```json
"specCharacteristic": [
  {"name": "Service Type", "characteristicValueSpecification": [{"value": "urn:ngsi-ld:service-category:8ef7dda5-956e-40ae-9060-714f4e0ea530"}]},
  {"name": "endpoint", "characteristicValueSpecification": [{"value": "https://api.atlas-cloud.eu/payments/v2"}]},
  {"name": "region", "characteristicValueSpecification": [{"value": "eu-west"}]},
  {"name": "auth_type", "characteristicValueSpecification": [{"value": "oauth2"}]},
  {"name": "usage_notes", "characteristicValueSpecification": [{"value": "Up to 50 requests per second per customer."}]},
  {"name": "monitoring", "characteristicValueSpecification": [{"value": true}]}
]
```

Resource specifications use `resourceSpecCharacteristic` and `resourceSpecCharacteristicValue` instead.

When a provider edits a specification, the form loads the stored values. Changing or clearing the type replaces the
plugin characteristics; the other characteristics are kept.

### Purchased services and resources

When a product is purchased, the services and resources that realize it keep the plugin characteristics. In
**My Inventory**, the details page of such a service or resource includes a **Plugin information** tab. It shows the
plugin name as the type and each field with its `label` from the manifest. The uploaded file, if any, is shown
separately, and the remaining characteristics are listed in their own tab.
