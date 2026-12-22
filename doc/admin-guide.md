# Administrator Guide

This guide explains how marketplace administrators manage the Business API Ecosystem through the default **BAE theme** web interface. It covers the **Administration** area and the controls for publishing Blog, News & Events, and FAQ content.

Installation, service connections, authentication providers, and deployment defaults are covered in the [Installation and Administration Guide](installation-administration-guide.md) and the [Configuration Guide](configuration-guide.md). Seller and customer workflows are covered in the [User Guide](user-guide.md).

Instructions and screenshots use the BAE interface with example data: the provider organization *Atlas Cloud Services*, a default catalog named *BAE Marketplace*, and example plugins, categories, and contact addresses.

(admin-access)=
## Accessing Administration

To access Administration, you need an account with the marketplace administrator role and must use your personal session. After signing in, the initial session is on behalf of your organization, so first switch to your personal session:

1. Sign in with your administrator account.
2. Open the user menu and select **Change session**.
3. Select your own username in the session list to switch from the organization session to your personal session.
4. Open the user menu again and select **Administration**.

The marketplace administrator role name is configured by the deployment.

![Change session list opened from an organization session, with the administrator's username at the end](images/admin/admin-personal-session.png)

In the personal session, the user menu includes **Administration**:

![User menu in the personal session with the Administration entry](images/admin/admin-user-menu.png)

The Administration page is available at `/admin` on the frontend. On a large screen, its sections appear in the left menu. On a small screen, use the **Administration** dropdown. **Categories** opens by default.

| Menu group | Section | Purpose |
| --- | --- | --- |
| Catalog | Default catalog | Create or update the marketplace's default catalog. |
| Catalog | Categories | Create and update the category hierarchy. |
| Catalog | Plugins | Install, upgrade, and remove service and resource plugins. Shown only to marketplace administrators. |
| Business | Verification | Attach a verifiable credential to a product specification. |
| Business | Revenue sharing | Open the operator revenue-sharing screen; see its current limitations below. |
| Config | Email | Configure outgoing email and contact-request recipients. |
| Config | Analytics | Configure analytics availability, dashboards, and guest-token access. |
| Config | Search | Configure the search engine connection and keyword format. |
| Config | Search & filters | Choose the primary category hierarchy and additional filters. |
| Config | Features | Enable or disable supported marketplace features. |

Accounts with the configured **certifier** role can also enter Administration to use **Verification**. Managing marketplace settings and plugins requires the administrator role.

![Administration page with the Catalog, Business, and Config menu groups and the Categories list](images/admin/admin-navigation.png)

## Saving changes

Opening a configuration section loads its current values. Edit the values and use that section's save button to apply your changes. Wait for the success message before leaving the section.

The **Features**, **Search**, **Search & filters**, and **Analytics** settings are saved by the Logic Proxy. Saved feature, search, and analytics values take precedence over their corresponding deployment defaults and persist across proxy restarts. **Email** settings and **Plugins** are managed by the Charging Backend, and catalog and category changes update the catalog service.

After saving, reload the marketplace to load the updated navigation, search behavior, and forms. Other users may also need to reload to see the changes.

The [settings managed through Administration](configuration-guide.md#settings-managed-through-administration) section of the Configuration Guide identifies the related deployment variables and the settings that still require deployment configuration.

(admin-default-catalog)=
## Default catalog

The default catalog provides the category roots used by the marketplace. Configure it before creating the category hierarchy. It is distinct from the catalogs managed by individual sellers.

1. Open **Administration → Default catalog**.
2. If a default catalog exists, the page displays its **Default catalog ID** and loads its name and description. Otherwise, it displays **No default catalog is currently configured**.
3. Enter a **Name**, up to 100 characters, and a **Description**. Both fields are required when creating the catalog.
4. Select **Save default catalog**.
5. Check that the success message and a default catalog ID are displayed.

Saving creates the catalog when none is configured, or updates the configured catalog.

![Default catalog page showing the default catalog ID, name, and description](images/admin/admin-default-catalog.png)

Once a default catalog is configured, the marketplace home page and the **Categories** page show its root categories. Categories that are not part of the default catalog hierarchy are no longer listed there.

(admin-categories)=
## Categories

Categories organize the products and offerings that sellers publish. They can form a hierarchy of root categories and nested categories. The **Categories** page displays the hierarchy with category names, status, last update, and edit actions.

With a default catalog configured, this page loads its associated category roots and their descendants. New root categories are associated with the default catalog. Nested categories are shown with their parent path, for example *Service categories / Security*.

![Categories list with two root categories and their nested categories](images/admin/admin-categories.png)

### Creating a category

1. Open **Administration → Categories** and select **Add new category**.
2. In **General**, enter a **Name**, up to 100 characters. Optionally enter a **Description** using the Markdown editor.
3. To create a root category, leave **Choose a parent category** switched off. To create a nested category, switch it on and select its parent from the hierarchy.
4. Select **Next** and review the summary, including the selected parent where applicable.
5. Select **Create category**. The interface returns to the category list after a successful save.

New categories are created with status **Active**.

![New category form with a name, a Markdown description, and Service categories selected as the parent](images/admin/admin-category-create.png)

![Category summary step before Create category is selected](images/admin/admin-category-create-summary.png)

> **Note:** Avoid the `&` character in category names. The Logic Proxy checks whether the name already exists without URL-encoding it, so creating a category such as *Cloud & Infrastructure* fails with a server error. Use *and* instead.

### Updating a category

1. In **Categories**, select the edit action for the root or nested category.
2. Update its name, description, parent selection, or status.
3. Select **Next** to review the summary.
4. Select **Update category**.

The editor supports **Active**, **Launched**, **Retired**, and **Obsolete** statuses. Retiring or marking a category obsolete can remove its association with the default catalog, so check the resulting browse hierarchy after saving.

![Update category form with the status selector and the parent category selection](images/admin/admin-category-update.png)

Category names also matter when configuring **Search & filters**: the primary root and category-based filter roots are looked up by their exact names. If you rename one of these roots, update the corresponding search configuration.

(admin-plugins)=
## Plugins

Plugins define the types of services and resources that sellers can register, together with their form fields and the processing performed when assets are created, activated, renewed, or terminated. Use **Administration → Plugins** to manage them from the browser. This section is visible only to accounts with the marketplace administrator role; the Charging Backend also rejects plugin operations from other accounts.

How to develop plugin packages, and how to manage them from the command line, is described in the [Plugins Guide](plugins-guide.md).

![Plugins page with the installation form and two installed plugins](images/admin/admin-plugins.png)

### Installing or upgrading a plugin

1. Open **Administration → Plugins**.
2. In **Plugin ZIP package**, choose a single, nonempty `.zip` package.
3. Select **Install plugin** and wait for the success message, *Installed <name> <version> successfully*.
4. Check that the plugin appears in **Installed plugins**.

The plugin's `package.json` identifies it. Uploading a package for a plugin that is already installed upgrades it, but only if the package has a newer version; installing the same or an older version is rejected. An upgrade cannot change a plugin's type between service and resource.

Once installed, the plugin is available immediately in the **Service type** or **Resource type** list of the matching specification form in **My Offerings**.

The Charging Backend validates the package before installing it. It reports, for example, a package that is not a valid ZIP file, a manifest that fails validation, a version that is not newer than the installed one, or a package that exceeds the configured size limits. The upload limit is set by `BAE_CB_MAX_UPLOAD_SIZE`, and the expanded package limits by `BAE_CB_PLUGIN_EXPANDED_MAX_BYTES` and `BAE_CB_PLUGIN_ARCHIVE_MAX_ENTRIES`.

If the interface reports that installation *may have completed* (for example, after a timeout), select **Refresh list** and check the installed version before trying again.

### Installed plugins

The **Installed plugins** table shows each plugin's name and ID, type (**Service** or **Resource**), version, author, and the catalog **Category ID** created for it. Select **Refresh list** to reload the table.

### Removing a plugin

1. Select **Delete plugin** in the plugin's row.
2. Confirm in the dialog. Deleting uninstalls the plugin and removes its category.

![Delete plugin confirmation dialog](images/admin/admin-plugin-delete.png)

A plugin cannot be removed while existing specifications reference it; the interface then reports that the plugin is in use. Only one plugin operation can run at a time, so a request made while another installation or removal is running is rejected and can be retried later.

(admin-verification)=
## Verification

Use **Verification** to attach a verifiable credential to a product specification. This action is available to marketplace administrators and authorized certifiers.

1. Open **Administration → Verification**.
2. In **Product ID**, enter the **product specification ID**.
3. Paste the credential into **Verifiable Credential**.
4. Select **Add**.
5. After the interface returns to Categories, check the product specification to confirm the credential was attached.

The credential is stored as the product specification's `Compliance:VC` characteristic. Uploading another credential replaces the previous value of that characteristic and preserves the other characteristics.

![Verification form with a product specification ID and an example credential](images/admin/admin-verification.png)

## Operator revenue sharing

**Administration → Revenue sharing** opens **Operator revenue sharing**. The current screen displays a static summary with example data; it is not calculated from marketplace transactions.

![Operator revenue sharing page with its static summary](images/admin/admin-revenue-sharing.png)

Providers can view their revenue-sharing information through **Profile → Revenue sharing**, as described in the
[User Guide](user-guide.md#revenue-sharing-and-external-account-services).

(admin-email)=
## Email

Use **Administration → Email** to configure the SMTP connection for outgoing messages, the recipients of requests submitted through **Contact us**, and the recipient of compliance notifications.

| Field | Value to provide |
| --- | --- |
| SMTP Server | Hostname of the outgoing mail server. Required. |
| SMTP Port | Port supplied by the mail service administrator. Required. |
| Source email | Sender address for outgoing messages. Required. |
| Email User | Username used to authenticate to the SMTP server. Required. |
| Email Password | Password used to authenticate to the SMTP server. Required only for the first configuration. |
| General inquiries destination email | Recipient for general contact requests. Optional. |
| Technical support destination email | Recipient for technical support requests. Optional. |
| Onboarding support destination email | Recipient for onboarding requests. Optional. |
| Legal support destination email | Recipient for legal support requests. Optional. |
| Compliance notifications destination email | Recipient of the notification sent when a provider requests the compliance validation of a product specification. It is not offered in **Contact us**. Optional; without it, the compliance team is not notified. |

![Email page with the SMTP settings, a stored password, the contact destinations, and the Test saved configuration and Save buttons](images/admin/admin-email.png)

1. Open **Email** and wait for the current configuration to load. The form stays disabled while it loads.
2. Fill in the SMTP fields. The form checks the format of the email addresses.
3. Enter the SMTP password when configuring email for the first time. Once a password is stored, the field shows *Password configured*: leave it blank to keep the stored password, or enter a new one to replace it. The stored password is never sent back to the browser.
4. Enter the contact destinations you need. Clear a destination field to remove it.
5. Select **Save** and wait for **Email configuration updated successfully**.
6. Select **Test saved configuration**.

**Test saved configuration** checks the connection, TLS negotiation, and authentication against the SMTP server using the saved settings, including any environment defaults, without sending an email. Save your changes before testing them. The result is one of the following:

- *SMTP connection, TLS and authentication checks passed. No email was sent.*
- *SMTP connection, TLS or authentication failed.* Check the saved settings and that the server is reachable from the Charging Backend.
- *The SMTP test timed out.*
- *The saved email configuration is missing or invalid.* Save a complete configuration first.

The test uses STARTTLS with certificate verification, so the SMTP server must offer STARTTLS and present a certificate trusted by the Charging Backend.

The request's support type determines the destination address. To check delivery end to end, submit a contact request and confirm it reaches the appropriate recipient.

(admin-analytics)=
## Analytics

Use **Administration → Analytics** to control analytics availability and configure the dashboards displayed by the marketplace. Obtain the analytics URL, dashboard IDs, and guest-token path from the analytics service administrator.

| Field | Purpose |
| --- | --- |
| Analytics enabled | Enables or disables the analytics integration. |
| Analytics URL | Base URL of the analytics service. |
| Dashboards | List of dashboards shown on the **Analytics** page. Each one is a tab, displayed in the order of the list. |
| Guest token path | Path used to request a Superset guest token. The form's default is `/api/v1/dome/guest_token/`. |

Each dashboard has the following fields:

| Field | Purpose |
| --- | --- |
| Label | Name of the dashboard tab. |
| Dashboard ID | Superset ID of the embedded dashboard. Each ID can be used only once. |
| Visible to | Roles that can see the dashboard: **All users**, **Seller**, **Org Admin (LEAR)**, and **Admin**. Select at least one. **All users** includes every role, so the other options are disabled while it is selected. |

A user sees every dashboard for which they have at least one of the selected roles. The proxy checks the roles again before issuing a guest token, so users cannot open a dashboard that is not displayed for them.

1. Set **Analytics enabled** as required.
2. Enter **Analytics URL** and **Guest token path**.
3. Use **Add dashboard** to add a dashboard, and enter its **Label**, **Dashboard ID**, and the roles that can see it. Use **Move up** and **Move down** to set the order of the tabs, and **Remove dashboard** to delete a dashboard.
4. Select **Save** and wait for the success message.
5. Reload the marketplace and open Analytics with an account authorized to view the intended dashboards.

The URL and guest-token path are required when saving, including when **Analytics enabled** is off. The dashboards list can be empty; in that case, users do not see any dashboard.

Prepare the dashboards and access permissions in the analytics service before configuring the integration. In particular, the analytics service must allow guest tokens for each configured dashboard ID; otherwise the dashboard tab displays an error.

### Using the analytics JSON editor

The **Provide analytics JSON** box contains the current configuration. It offers two actions:

- **Load JSON** copies the JSON values into the form for review. Select **Save** to apply the form values.
- **Save JSON** validates and saves the values in the JSON editor directly.

For example, replace the illustrative URL and IDs below with values supplied for your deployment:

```json
{
  "analyticsEnabled": true,
  "analytics": "https://analytics.example.org",
  "analyticsDashboards": [
    { "label": "Spend Analysis", "dashboardId": "spend-dashboard-id", "roles": ["all"] },
    { "label": "Traffic Analysis", "dashboardId": "traffic-dashboard-id", "roles": ["seller"] },
    { "label": "Financial Analysis", "dashboardId": "financial-dashboard-id", "roles": ["orgAdmin"] },
    { "label": "Usage Monitor", "dashboardId": "usage-dashboard-id", "roles": ["admin"] }
  ],
  "analyticsSuperset": {
    "guestTokenPath": "/api/v1/dome/guest_token/"
  }
}
```

Use the JSON object shown above, with a Boolean `analyticsEnabled` value and non-empty strings for the URL and guest-token path. The `roles` of each dashboard accept `all`, `seller`, `orgAdmin`, and `admin`.

The same dashboards list can be provided as the deployment default with the `BAE_LP_ANALYTICS_DASHBOARDS` variable, see the [Configuration Guide](configuration-guide.md#settings-managed-through-administration).

![Analytics page with the JSON editor, the availability switch, the analytics URL, the dashboards list, and the guest-token path](images/admin/admin-analytics.png)

(admin-search)=
## Search

**Administration → Search** configures the external search engine connection. It is separate from **Search & filters**, which controls the category and filter choices presented to users.

The [TMF Search Engine](https://github.com/SEAMWARE/tmf-search-engine) provides searches over indexed product offerings and catalogs. Its [API usage guide](https://github.com/SEAMWARE/tmf-search-engine/blob/main/doc/api-usage-guide.md) describes the search endpoints and filter behavior.

1. In **Search engine URL**, enter the search service's base URL reachable by the Logic Proxy.
2. When using TMF Search Engine, leave **Use query keyword** switched off. The service receives keywords in the URL path.
3. Select **Save** and wait for the success message.
4. Reload the marketplace and check a keyword search.

The keyword formats are:

| Use query keyword | Product search request | Catalog search request |
| --- | --- | --- |
| Off | `/api/SearchProduct/<keyword>` | `/api/SearchCatalog/<keyword>` |
| On | `/api/SearchProduct?query=<keyword>` | `/api/SearchCatalog?query=<keyword>` |

The proxy adds these paths to **Search engine URL**. Coordinate the keyword format with the search service administrator and run a keyword search after saving to verify the connection.

An empty **Search engine URL** disables the external search integration. This also changes the search availability advertised to the frontend.

![Search page with the search engine URL and the Use query keyword switch](images/admin/admin-search.png)

(admin-search-filters)=
## Search & filters

Use **Administration → Search & filters** to choose the marketplace's primary category hierarchy and additional search filters. Category-based settings can also expose choices in the offering form.

### Primary categories

Choose **Primary categories mode**:

| Mode | Behavior |
| --- | --- |
| `catalogFirstLevel` | Uses the category roots supplied by the default catalog directly as the primary categories. Primary root name and additional filters are disabled. |
| `rooted` | Finds a root category by **Primary root name** and uses its immediate children as the primary categories. Additional filters can be configured. |

For `rooted` mode, create the intended root and child categories first. Enter the exact root name in **Primary root name**; matching is case-sensitive. A root that cannot be found produces no primary category choices.

> **Note:** Selecting `catalogFirstLevel` clears the primary root and additional filters from the form. Saving in this mode stores an empty filter list. Copy the current JSON first if you will need to restore a previous rooted configuration.

### Additional filters

In `rooted` mode, select **Add filter** and fill in the following fields:

| Field | Purpose |
| --- | --- |
| Name | Required identifier sent with the filter. For a configured filter, use a name supported by the search service. |
| Label | Optional display label; the name is used when no label is supplied. |
| Source | `configured` for manually defined options, or `categoryRoot` for options from a category hierarchy. |
| Root name | For `categoryRoot`, the exact name of the root whose immediate children provide the options. |
| Offer form placement | For `categoryRoot`, where to show the filter in the offering form. |

With source **configured**, use **Add option** to define each option's required **Option name** and optional **Option label**. Select **Remove** to remove an option, or **Remove filter** to remove the entire filter. The option name is the value sent to the search service; the label controls its presentation. Configured filters use a flat list of options.

With source **categoryRoot**, define the options by creating child categories under the named root in **Categories**. Names must match the existing category roots exactly.

Category-based filters match the categories attached to offerings. TMF Search Engine supports two ways to combine selected categories: **flat** matches any selected category; **grouped** matches any selection within a category root and requires a match across each selected root. For example, grouped filtering can combine a service category with a deployment model. The search service administrator configures this behavior using the same default catalog as the marketplace; see [Search engine integration](configuration-guide.md#search-engine-integration).

Configured filters match additional indexed offering attributes. For example, a **Procurement type** filter can offer `online` and `tailored` options using the engine's supplied procurement mapper. Before adding a configured filter, agree its **Name** and option values with the search service administrator so they match the deployed filter definitions. The engine's [custom mapping guide](https://github.com/SEAMWARE/tmf-search-engine/blob/main/doc/custom-mapping-guide.md) explains how those definitions are configured.

**Offer form placement** supports these values:

| Value | Behavior |
| --- | --- |
| `none` | Does not add a dedicated field for this filter to the offering form. |
| `generalInfo` | Displays the category-based field in the offering form's General Info section. Only one filter can use this placement. |
| `categorySection` | Displays the category-based field in the offering form's Categories step. |

Offer form placement applies only to `categoryRoot` filters. Changing a filter to `configured` resets its placement to `none`. Changing it to `categoryRoot` clears its manual options.

Select **Save** to save the mode, root, and complete filter list together. Reload the marketplace and check the search choices and offering form.

### Using the searchFilters JSON editor

The **Provide searchFilters JSON** box contains the current configuration. **Load JSON** copies values into the form for review; select **Save** to apply the form values. **Save JSON** saves the values in the JSON editor directly.

Paste only the search-filter configuration object, without wrapping it in a `searchFilters` property. For example:

```json
{
  "primaryCategoriesMode": "rooted",
  "primaryRootName": "Service categories",
  "filters": [
    {
      "name": "deploymentModel",
      "label": "Deployment model",
      "source": "categoryRoot",
      "rootName": "Deployment models",
      "offerFormPlacement": "categorySection"
    },
    {
      "name": "procurementType",
      "label": "Procurement type",
      "source": "configured",
      "children": [
        { "name": "online", "label": "Online purchase" },
        { "name": "tailored", "label": "Tailored procurement" }
      ]
    }
  ]
}
```

Before using this example, create **Service categories** and **Deployment models** as category roots. Have the search service administrator configure `procurementType` with the supplied `dome:map_procurement_type` mapper and index the offerings. The mapper assigns `tailored` when the offering's first price plan uses custom pricing, and `online` otherwise.

![Search & filters page in rooted mode, with a categoryRoot filter and a configured filter with two options](images/admin/admin-search-filters.png)

(admin-features)=
## Features

Use **Administration → Features** to enable or disable the following marketplace capabilities. Each row includes the feature name, a description, its configuration key, and a switch.

| Feature | Configuration key | Effect |
| --- | --- | --- |
| Quotes | `quotesEnabled` | Enables quote-request flows and quote pages. |
| Purchases | `purchaseEnabled` | Enables shopping-cart and checkout actions. |
| Tendering | `tenderingEnabled` | Enables tendering features. |
| Data space | `dataSpaceEnabled` | Enables data-space fields in organization and offering forms. |
| DSP | `dspEnabled` | Enables DSP-related dataspace contract and schema fields. |
| Catalog management | `catalogManagementEnabled` | Enables seller catalog list, creation, and update screens in My Offerings. |
| Launch validation | `launchValidationEnabled` | Enables launch-validation requests for offerings. |
| Sovereignty assessment | `sovereigntyAssessmentEnabled` | Lets provider organizations upload their cloud sovereignty assessment and show its score on their public profile. See [Sovereignty assessment](user-guide.md#sovereignty-assessment). |
| Tender dev actions | `tenderDevButtonsOpenCloseEnabled` | Enables the development controls for opening and closing tenders. |

1. Open **Features** and review the current switches.
2. Turn each feature on or off as required.
3. Select **Save** and wait for **Features configuration saved successfully**.
4. Reload the marketplace and check the affected navigation or workflow.

Configure the supporting service integrations before enabling their features. **Quotes** and **Tendering** require their corresponding service integrations.

Saved switches override the corresponding environment defaults. To change a saved value, return to **Features**, change the switch, and save again.

![Features page with the feature switches](images/admin/admin-features.png)

(admin-content)=
## Managing Blog, News & Events, and FAQs

Administrators manage public content from the corresponding public page.

| Content | Frontend page | Create action |
| --- | --- | --- |
| Blog | `/blog` | Add a new entry |
| News & Events | `/news` | Add news/event |
| FAQs | `/faq` | Add FAQ |

### Creating content

1. Sign in as an administrator and open the relevant page.
2. Select its create action. This opens the entry editor with the relevant **Content type** selected.
3. For **Blog** or **News / Event**, enter a **Title**, review the generated **URL slug**, and enter the **Content**.
4. Optionally supply a featured image, meta description, excerpt, tags, author, and date. Tags are entered as a comma-separated list. Meta descriptions have a 160-character limit; excerpts have a 300-character limit.
5. For **FAQ**, enter the **Question** and **Answer** instead. The editor hides the article-specific fields.
6. Select **Create entry**. The interface returns to the corresponding public page after creation.

Article slugs use lowercase letters, numbers, and hyphens and must be unique across the stored entries. Saving publishes the content on its corresponding public page.

![Entry editor for a News / Event with title, slug, metadata, date, featured image, and Markdown content](images/admin/admin-content-create.png)

![Entry editor for an FAQ, with only the Question and Answer fields](images/admin/admin-content-faq-create.png)

### Editing and deleting content

When you are signed in as an administrator, each entry on the public page shows an edit action (pencil) and a delete action (bin). The article detail page provides the same actions.

![News & Events page with the edit and delete actions of an entry](images/admin/admin-content-news.png)

![FAQ page with the edit and delete actions of a question](images/admin/admin-content-faq.png)

To edit an entry, select its edit action. The editor loads the saved fields; change them and select **Update entry**. The interface returns to the public page after the update is saved.

To delete an entry, select its delete action and confirm in the dialog. Deleting an entry cannot be undone.

![Delete entry confirmation dialog](images/admin/admin-content-delete.png)

<!-- Implementation reviewed: BAE-Frontend 5148d4fd (src/app/pages/admin incl. plugins and email, src/app/pages/dome-blog, src/app/offerings/faq, src/app/data, src/app/services); business-ecosystem-logic-proxy fa34cb9e (controllers/admin.js, controllers/tmf-apis/catalog.js, controllers/domeBlog.js, controllers/contactUs.js, lib/search.js, server.js); business-ecosystem-charging-backend 899517e0 (wstore/asset_manager/resource_plugins, wstore/admin/users); SEAMWARE/tmf-search-engine b7ab31f (src/app/api/routes.py, src/app/models/api.py, src/app/search, src/app/mappers/dome.py, doc). Deployment defaults were inspected in the local config.js working copy. -->
