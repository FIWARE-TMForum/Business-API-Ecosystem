# User Guide

This guide explains how to use the Business API Ecosystem marketplace with its default **BAE theme** to discover services,
purchase and manage products, and publish offers as a provider. Instructions and screenshots use the BAE
interface and its English labels. The screenshots show sample organizations and offers, such as the provider
*Atlas Cloud Services* and the customer *Northwind Logistics*.

Access to workspaces and actions depends on your permissions and the features enabled by the marketplace operator.

(admin)=
(manage-categories)=
(manage-idps)=
Marketplace administration is covered in the separate [Administrator Guide](admin-guide.md).

| Task | Where to go |
| --- | --- |
| Update personal or organization information | User menu → **Profile** → **Profile settings** or **Company settings**. |
| Maintain billing details | **Profile** → **Billing**. |
| Share a sovereignty assessment | **Profile** → **Sovereignty Assessment**. |
| Discover services | **Browse** → **Services**. |
| Browse provider catalogues | **Browse** → **Providers catalogues**. |
| Complete a purchase | Cart icon or user menu → **My shopping cart**. |
| Review purchases, sales, and invoices | User menu → **Product Orders**. |
| Manage acquired products and subscriptions | User menu → **My inventory**. |
| Publish specifications and product offers | User menu → **My Offerings**. |
| Negotiate a tailored offer | User menu → **Quotes**. |
| Invite providers to respond to a request | User menu → **Tenders**. |
| View marketplace reports | User menu → **Analytics**. |

## Getting started

You can browse public offers and provider pages before signing in. Select **Login** to authenticate using the method
provided by your marketplace. Follow the identity provider's instructions or, for credential-based login, complete the
wallet verification shown in the redirected page or QR-code window.

After login, the header shows the initials of the active account. Open this menu to access your profile, orders,
inventory, and other workspaces. The initial session represents your organization. Check the organization shown in the
menu before creating offers, submitting requests, or ordering products: those operations use the active session.

On small screens, open the main menu to access the navigation and account options. Use the appearance selector to
choose **Light**, **Dark**, or **System** as the display mode.

![User menu of an organization session](images/user/ug-01-user-menu.png)

## Using Organizations

An organization has its own profile, billing addresses, specifications, offers, orders, and inventory. Work in the
organization session when acting on its behalf. Your permissions within that organization determine the actions available.

To change session when **Change session** is available:

1. Open the user menu in the header.
2. Select **Change session**.
3. Choose the organization to represent, or choose your own username to use your personal session.
4. Check the name in the user menu before continuing.

The profile and workspace lists reload for the selected session. Choose the session before preparing an order or editing
a specification or offer.

Marketplace administrators access Administration through their personal session. First switch to your own username,
then reopen the user menu and select **Administration**. The [Administrator Guide](admin-guide.md) explains that workflow.

![Change session menu listing an organization and the personal username](images/user/ug-02-change-session.png)

## Profile Configuration

Open the user menu and select **Profile** to open the **Settings** page. The side menu lists the settings of the
active session:

| Entry | Content |
| --- | --- |
| **Profile settings** | Account and personal information, in a personal session. |
| **Company settings** | Organization information, credentials, and contacts, in an organization session. |
| **Billing** | Billing addresses used at checkout. |
| **Revenue sharing** | Revenue-sharing information of the provider. |
| **Payment dashboard** | Opens the payment provider's portal in a new tab. |
| **Sovereignty Assessment** | EU Cloud Sovereignty Assessment results, in an organization session, when the feature is enabled. |

On small screens, open the side menu with the **Profile** button next to the page title.

### Personal information

In a personal session, **Profile settings** shows two sections. **Account** displays the user ID, email, and access
token of the authenticated account; they cannot be edited. **Personal information** holds the editable profile:

- **Name** and **Lastname**, which are required.
- Treatment, gender, marital status, and nationality. Each choice list includes **I'd rather not say**.
- Birth date, city of birth, and country of birth.

Select **Save changes** to save the profile.

![Profile settings with the account and personal information](images/user/ug-03-personal-profile.png)

### Company settings and contacts

In an organization session, **Company settings** displays the organization profile. Organization administrators can
edit it; other members see it in read-only mode. The header shows whether the organization is a **Provider** or a
**Customer**.

**Company information** contains:

| Field | Information to provide |
| --- | --- |
| Company legal name | Organization name; required. |
| Organization identifier | Identifier of the organization in the identity provider, such as its VAT number; read-only. |
| Company website | Organization website. |
| Country | Select the organization's country; required. |
| Logo | Select **Upload** to choose an SVG or PNG image of up to 3 MB, **Replace** to change it, or **Remove logo**. Use a square logo, such as 160x160 px, with a transparent background. The logo is uploaded when the profile is saved. |
| Description | Public organization description, shown on the provider page. Markdown formatting is rendered when the profile is displayed in read-only mode. |

Where dataspace integration is enabled, the section also includes **Contract Management Address**,
**Contract Management Client ID**, and **Contract Management Scopes**. They connect the organization with the
contract management service of its data space connector. Use the connection details supplied by the operator of your
connector; enter multiple scopes separated by commas. See the [Data Space Integration Guide](dataspace-guide.md).

**Credentials Management** issues, manages, and revokes the organization's credentials. Select
**Go to Credential Issuer** to open the credential issuer configured for the marketplace in a new tab. The button is
disabled when no issuer is configured.

**Contact information** lists the organization's public contacts as cards. To add one:

1. Select **Add new contact**.
2. Enter a **Category type** identifying the contact, such as “Commercial” or “Technical”, up to 50 characters.
3. Choose the **Medium type**: **Email**, **Phone Number**, or **Postal address**, and supply its details. For a phone,
   select the country prefix.
4. Select **Save contact** to add the card. **Cancel** discards it.
5. Select **Save changes** at the bottom of the page to save the organization profile, including the contact changes.

Use the actions of a card to edit or delete a contact, then save the profile with **Save changes**. Organization details
and contacts are used on public provider pages and when preparing compliance requests.

Marketplace themes can adapt this form to their onboarding rules. With the DOME theme, for example:

- The company legal name and the country cannot be changed once saved, and the website is required.
- The postal address (city, state or province, postal code, and street) is part of **Company information** and is
  required; it uses the organization's country.
- **Contact information** offers email and phone contacts, and at least one email contact is required.
- If the organization is missing information that it needs to operate on the platform, such as its country, email, or
  payment information, the marketplace shows a notice. Select **Open organization profile** in the notice to complete
  the missing data. Payment gateway settings are under **Payment dashboard**.

![Company settings with the company information](images/user/ug-04-org-profile.png)

![Organization contact cards and the new contact form](images/user/ug-04-org-contacts.png)

### Billing addresses

Open **Profile** → **Billing** to maintain the addresses used at checkout. Organization administrators maintain
the addresses of their organization.

**My billing addresses** lists the saved addresses. The preferred one shows the **Preferred** tag; click another
address to make it the preferred billing address. Use the edit action of an address to open **Edit billing address**,
change the fields, and select **Update billing address**.

To create an address, complete the form under the list:

| Field | Required information |
| --- | --- |
| Title | A name that helps you recognize the address. |
| Country | Select a country. |
| City | City or town. |
| State / Province | State, province, or region. |
| ZIP / Postal Code | Postal code. |
| Street Address | Street and building details. |
| Email | Billing contact's email address. |
| Phone number | Billing contact's number, with the country prefix selected separately. |

You can also choose a **Phone Type**: Mobile, Landline, Office, Home, or Other. Select **Add billing address** to save.

These addresses are also available in checkout and when submitting subscription changes.

![Billing address list](images/user/ug-05-billing-addresses.png)

![Add billing address form](images/user/ug-05-billing-address-form.png)

### Revenue sharing and payment dashboard

Select **Profile** → **Revenue sharing** to view the provider's revenue-sharing information. The report presents the
sections, values, and links supplied for the active account.

**Payment dashboard** opens the connected payment provider's portal in a new tab. Use it to manage the payment services
associated with your account.

![Provider revenue sharing information](images/user/ug-06-revenue-sharing.png)

(sovereignty-assessment)=
### Sovereignty assessment

When the marketplace administrator enables **Sovereignty assessment** (see
[Features](admin-guide.md#admin-features)), provider organizations can share the results of the
[EU Cloud Sovereignty Assessment](https://commission.europa.eu/document/09579818-64a6-4dd5-9577-446ab6219113_en)
and show their score on their public provider page. The results are imported from the report generated by the EU
assessment tool; the marketplace does not run the assessment and does not receive the results automatically.

To import or update the results, as an organization administrator:

1. Complete the assessment with the EU framework and download the TXT report. **Go to EU Framework** opens it.
2. Open **Profile** → **Sovereignty Assessment** in the organization session.
3. Select **Upload assessment**.
4. In **Import assessment results**, drag the TXT report into the drop area or select **browse files**. The marketplace
   reads the report and rejects files that are not TXT files or not EU Cloud Sovereignty assessment reports.
5. Select **Import results**.

The page then shows:

- **Assessment score**: the **Sovereignty score**, as a percentage, and the **Overall SEAL** level.
- **Breakdown by objective**: the score of each of the eight objectives: Strategic, Legal & Jurisdictional, Data & AI,
  Operational, Supply Chain, Technology, and Security & Compliance Sovereignty, and Environmental Sustainability.

**Show assessment on public profile** controls whether the score and SEAL level appear on the organization's public
provider page. It is switched on for a first import, and the change is saved immediately. Importing a new report
replaces the previous results and keeps this choice. Other members of the organization see the results in read-only
mode.

![Sovereignty Assessment page with the score and the breakdown by objective](images/user/ug-06-sovereignty.png)

![Import assessment results dialog](images/user/ug-06-sovereignty-import.png)

![Public provider page with the sovereignty score and SEAL level](images/user/ug-06-sovereignty-public.png)

## Customer

### List Available Offerings

Open **Browse** → **Services** to discover offers. From **Home**, you can also select **Browse services**, enter keywords
in the home page's search box, or select **View Services** on a category card to open its offers.

On the results page:

1. Select a category from the heading's dropdown, or choose **All Categories**.
2. Enter keywords in the search box and select **Search**, where keyword search is available.
3. Use the filter buttons above the results to select relevant values. Available filters and their labels are defined by
   the marketplace; examples include delivery model, compliance level, sector, and procurement type.
4. Narrow the category selection using the **Filters** sidebar or **Categories** panel.
5. Use **Clear all** to reset filters, and the grid/list controls to change the presentation.
6. Use the page controls below the results to move between pages, then open an offer to review it. When the total
   number of results is not available, the page shows **Load more** instead.

The selected values are reflected in the filter controls. Filters can support multiple values, depending on their setup.

Open **Browse** → **Providers catalogues** to browse published catalogues. Use the search box to find a catalogue,
choose grid or list view, and open a catalogue card. Its page shows the provider's description, country, support contacts,
and the catalogue's services. When the provider shares its sovereignty assessment, the page also shows its
**Sovereignty score** and **Overall SEAL** level; see [Sovereignty assessment](#sovereignty-assessment). Use
**Browse services**, the category selector, and the service filters to explore its offers.

![Service search results with category selector and grid/list controls](images/user/ug-07-search.png)

![Providers catalogues list](images/user/ug-08-catalogues.png)

![Provider catalogue page with support contacts](images/user/ug-08-catalogue-page.png)

### Offering details

Open an offer to review its overview and provider. The details page groups information into three tabs:

| Tab | Information available |
| --- | --- |
| Overview | Product description, how it works, key features, business benefits, use cases, FAQs, and product attachments. |
| Pricing | Available price plans, configuration options, and usage metrics. |
| Compliance | Certification level, compliance evidence, terms and conditions, downloadable terms documents, and SLA information where provided. |

The page also identifies the offer version, last update, product, and owner. Use **Read more** or **Read all** where shown
to expand longer descriptions, and select attachment actions to open supporting documents.

Sign in to acquire an offer. **Add to cart** opens the configuration and pricing drawer. For tailored offers, use
**Request for a quote** to send the provider your requirements; see [Quotes](#quotes).

![Offer details Overview tab](images/user/ug-09-offer-overview.png)

![Offer details Pricing tab](images/user/ug-09-offer-pricing.png)

![Offer details Compliance tab](images/user/ug-09-offer-compliance.png)

### Create Order

First select the organization or personal session that will make the purchase and ensure it has a billing address.

To add an offer to the cart:

1. Open the offer and select **Add to cart**.
2. Choose a price plan. A free offer is identified as free.
3. Set the configuration options shown for the plan. Depending on the option, select a value, use a range control, or
   turn a Boolean switch on or off. Optional options can be enabled or disabled.
4. For a plan with a configuration profile, review the predefined values.
5. Where usage metrics are shown, enter sample usage values to simulate the price. These values provide an estimate;
   charges for usage depend on the service usage actually recorded.
6. Review the displayed charges and accept the terms and conditions when the acceptance checkbox is shown.
7. Select **Add to cart**. You can use **Undo** in the confirmation message to remove the item just added.

A plan can include several charges, such as a one-time setup charge and a recurring subscription. Review each component
and its charging period.

![Purchase drawer with price plan and configuration options](images/user/ug-10-purchase-drawer.png)

![Terms acceptance and calculated charges in the purchase drawer](images/user/ug-10-purchase-drawer-terms.png)

![Shopping cart](images/user/ug-10-cart.png)

Open the header's cart icon to review the cart, or choose **My shopping cart** from the user menu to open checkout.
Remove any unwanted items before submitting the order.

At checkout:

1. Review the **Contact Person** details for the session.
2. Select a **Billing Address**. Use **Add** to create another address; the form is displayed directly if none exists.
3. Optionally enter an **Order Note** for the provider.
4. Review **Your Order**, including the selected offers and charges.
5. Select **Checkout**.
6. Complete the payment-provider flow if the marketplace redirects you for payment, then return to the marketplace.

The subsequent fulfillment follows the payment and service delivery mode set by the provider. Track the request in **Product Orders**
and the acquired products in **My inventory**.

![Checkout with contact, billing address, order note and order summary](images/user/ug-11-checkout.png)

### Manage Requested Orders

Open **Product Orders** from the user menu and select **Product Orders** → **As Customer**.

Use **Filter by action** to select acquisition (**Add**), configuration change (**Modify**), or termination (**Delete**)
orders. Use **Filter by status** to narrow the list to Acknowledged, In Progress, Partial, Completed, Failed, Pending,
or Cancelled orders.

Each row identifies the order, state, billing address, and date. Open its details action to see the full order ID,
customer and billing information, and individual items. Item details include the selected price plan, action, and state.
An order can contain items at different stages; review the item states as well as the overall order state.

Use the notes action to open **Order Notes**. Read the conversation, type a message, and select **Send** to add it to
the order. Notes include their author and date.

![Customer product orders list with filters](images/user/ug-12-orders-customer.png)

![Order details dialog](images/user/ug-12-order-details.png)

### Invoices

Open **Product Orders** → **Invoices** → **As Customer**. The list shows the invoice date, number, tax-inclusive amount,
and state.

Use the download action to retrieve an invoice. Open its details to inspect **Applied Billing Rates**, including the
charge name, description, type, amount, related product, and covered period where present.

![Customer invoices list](images/user/ug-13-invoices.png)

![Applied billing rates of an invoice](images/user/ug-13-invoice-details.png)

### Manage Acquired Products

Open **My inventory** from the user menu. The workspace contains **Products**, **Services**, and **Resources**.

In **Products**, filter by Created, Active, Suspended, or Terminated to find an acquisition, and use the grid/list
controls to change the presentation. Open the product name to review it: the **Overview** tab shows its description,
start date, billing account, and selected price plan; **Pricing** shows the plan and configuration; and
**Services & resources** lists the service and resource instances associated with the product.

For an active product, use **Modify characteristics** to request a change:

1. Open the product card's **Modify characteristics** action.
2. Review the current configuration and choose the new price plan and option values in the drawer.
3. Accept the terms and conditions, and select **Modify Characteristics**.
4. Select the billing address for the change and choose **Confirm changes**.
5. Complete payment if requested, then follow the **Modify** order in **Product Orders**.

To end an active subscription, select **Unsubscribe**, confirm the subscription, and complete the billing-address
selection shown for the termination request. Track the resulting **Delete** order in **Product Orders**.

In **Services** and **Resources**, filter the records by their available states and open a record's ID to inspect its
description and characteristics. These records describe the service or resource instances associated with acquisitions.

![Product inventory with status tabs and product actions](images/user/ug-14-inventory.png)

![Acquired product details](images/user/ug-14-product-details.png)

![Unsubscribe confirmation](images/user/ug-14-unsubscribe-confirmation.png)

![Modify characteristics drawer](images/user/ug-15-modify-characteristics.png)

![Billing address selection to confirm the change](images/user/ug-15-billing-confirmation.png)

## Seller

### Seller workspace

Open the user menu and select **My Offerings**. This workspace is available to accounts with provider permissions in
the active session.

The sidebar separates the objects used to build and sell a service:

| Section | Purpose |
| --- | --- |
| Product offers | Define how customers acquire a product, including categories, terms, prices, and procurement. |
| Specifications → Products | Describe the product, its presentation, configurable options, supporting specifications, and compliance evidence. |
| Specifications → Services | Define service specifications that can be linked to a product. |
| Specifications → Resources | Define resource specifications that can be linked to a product. |
| Pay per use metrics | Define the measurements available for usage-based pricing. |
| Catalogues | Manage your catalogues when catalogue management is enabled. |

The sidebar shows counts for each type. Lists provide status tabs, row actions, last-update information, and **Load more**
when further records are available.

A typical publication workflow is:

1. Prepare and validate service and resource specifications if the product needs them.
2. Define and validate pay per use metrics if the offer will use usage-based pricing.
3. Create a product specification and validate it for use in offers.
4. Create a product offer, select its product specification, and complete its commercial details.
5. Preview the result and publish the offer from **Product offers**.

Specification validation makes a specification available for use in the marketplace's forms. Compliance verification
submits evidence for assessment. Offer publication makes the commercial offer available to customers.

**Saving step by step.** The specification and offer editors store your work as you go. Once the mandatory steps of a
form are complete, **Save and continue** creates the record as a draft, and each following **Save and continue**
updates it with the fields you changed. Steps that have nothing new to store show **Continue** instead. While creating
a record, the step indicator only returns to steps already reached; new steps are reached with **Save and continue**.
When editing, you can open any step directly.

If you leave an editor with unsaved changes, a dialog lets you stay and continue editing, discard the changes, or save
them before leaving. For a record that has already been saved, discarding keeps everything up to the last save.

Drafts can be deleted permanently from their list's **Draft** tab. Deleting a validated or published record only marks
it as deleted.

![My offerings workspace with product offers](images/user/ug-16-workspace.png)

![Product specifications list](images/user/ug-16-product-specs.png)

### Manage Catalogs

When **Catalogues** is available in the sidebar, create a catalogue before selecting it in a product offer:

1. Open **Catalogues** and select **Add new catalogue**.
2. Enter a **Name**, up to 100 characters, and an optional Markdown **Description**.
3. Select **Next step** and review the summary.
4. Select **Create catalogue**.
5. Use the catalogue's actions menu to **Publish** it when ready.

Use **Edit** to update the name and description, review the summary, and select **Update catalogue**. Publication is
managed through the list actions: **Publish**, **Unpublish**, and **Delete**, according to the catalogue's current state.
Unpublish a published catalogue before deleting it.

When the marketplace uses automatic catalogue assignment, the offering workflow assigns your provider catalogue.

![Catalogue list with the actions menu](images/user/ug-17-catalogues.png)

![Catalogue summary before creation](images/user/ug-17-catalogue-summary.png)

### Service and resource specifications

Open **My Offerings** → **Services** or **Resources** and use the add-new-specification button.

1. In **General Info**, provide a **Name**, up to 100 characters, and an optional **Description**.
2. If the marketplace has service or resource plugins installed, choose a **Service type** or **Resource type**, or
   keep **No service type** / **No resource type**. See [Service and resource types](#service-and-resource-types).
3. Select **Save and continue**. If you selected a type, complete the **Service details** or **Resource details** step
   and select **Save and continue** again. The specification is stored as a draft when the general information, and the
   details of the selected type, are complete.
4. In **Configuration options**, add any configurable parameters using the
   [configuration-option editor](#configuration-options).
5. Select **Save and create service** / **Save and create resource**, or **Save changes** when editing. The dialog confirms that the specification has been
   saved and asks whether to validate it now: choose **Validate service specification** /
   **Validate resource specification**, or **Later** to keep it as a draft.

Drafts let you return to the work later. Validated service and resource specifications can be selected in a product
specification. Use the list's **Draft**, **Validated**, and **Deleted** tabs and its **Edit**, **Validate**, and **Delete**
actions to manage them.

![Service specification General Info](images/user/ug-18-service-spec-general.png)

![Saved service specification with the option to validate it now](images/user/ug-18-service-spec-save-dialog.png)

(service-and-resource-types)=
#### Service and resource types

Marketplace administrators can install plugins that define types of services and resources, such as a managed API or
a dataset. When at least one plugin of the corresponding kind is installed, the specification form changes:

- **General Info** shows a **Service type** or **Resource type** list with the installed types. The default option,
  **No service type** or **No resource type**, creates an ordinary specification with the steps described above.
  Types shown as *unavailable* cannot be selected yet.
- When you select a type, a new **Service details** or **Resource details** step appears between **General Info** and
  **Configuration options**. It shows the name of the selected type and the information that the type requires.

![General Info step with the Managed API Access service type selected](images/user/ug-18-service-type.png)

In the details step:

- Fields marked with a red asterisk are required. **Save and continue** stays disabled until they are completed.
- Fields can be text boxes, multiline text, lists of options, or checkboxes. Some fields have a default value or an
  example of the expected format.
- Some types require a file. In that case, the step starts with a **Service file** or **Resource file** field that lists
  the accepted file types. The file is uploaded when you save the specification.

![Service details step of the Managed API Access type](images/user/ug-18-service-details.png)

![Resource details step of the Dataset Package type, with the required file and its accepted types](images/user/ug-18-resource-details.png)

When you save, the marketplace checks the information against the selected type, which can also apply its own rules.
If it is not valid, the specification is not saved and an error message explains the problem.

The values you enter are stored in the specification and are kept by the services and resources that customers
purchase. In **My Inventory**, their details page shows them in a **Plugin information** tab.

When you edit a specification, you can change its type or set it back to **No service type** / **No resource type**.
This replaces the information of the previous type; the configuration options are kept.

Developers and administrators can find how types are defined and installed in the [Plugins Guide](plugins-guide.md).

### Manage Product Specifications

Open **My Offerings** → **Products** and select **Add new product specification**. The editor contains the following
steps; use **Save and continue** (or **Continue**) to advance and **Back** to return.

| Step | Fields and actions |
| --- | --- |
| General Info | Required product name and product image; optional supporting attachments. |
| Product details | Required product description and How it works; optional key features, business benefits, and use cases. |
| Configuration options | Optional configurable parameters that can be used in pricing and acquisition. |
| Dataspace configuration | Connection and policy information when dataspace functionality is enabled. |
| Service specifications | Optional links to validated service specifications. |
| Resource specification | Optional links to validated resource specifications. |
| FAQs | Optional product questions and answers. |
| Compliance profile | Self-attestation and supporting compliance documents. |

**General Info.** Enter a name of up to 100 characters and upload a product image. The image selector accepts SVG, PNG,
JPG, and GIF, with a displayed limit of 3 MB. You can replace or remove the selected image. Add optional PDF or Word
attachments with the supporting-document selector; its displayed limit is also 3 MB per file.

**Product details.** Complete **Product description** and **How it works**, using the Markdown editor and preview. Each
editor displays a 2,000-character limit. These texts appear in the public offer's Overview tab.

Use **Add key feature**, **Add business benefits**, and **Add use cases** to describe the product in more detail. Each
entry has a name and description; a key feature also has an icon. Save the entry, then use its row menu to edit or delete
it. These entries appear as distinct sections of the public product page.

**Linked specifications.** Search for validated service and resource specifications, select the ones used by the product,
and remove selected entries with their remove controls. Use **Manage service specifications** or **Manage resource
specifications** to open the corresponding list in a new tab, for example to create or validate a specification without
leaving the product editor.

**FAQs.** Select **Add FAQ**, then enter the question and answer. A question can contain up to 200 characters and an
answer up to 2,000. Expand an entry to edit it, or remove it with its delete action.

**Saving and validating.** Nothing is stored until **General Info** and **Product details** are complete. Selecting
**Save and continue** on **Product details** creates the specification as a draft; every later **Save and continue**
stores the changes made in the current step. On the last step, select **Save and finish**, or **Save changes** when
editing. The dialog confirms that the specification has been saved and asks whether to validate it now: choose
**Validate product specification** to make it available for offers, or **Later** to keep it as a draft. Validation is
only enabled when all the required steps are complete.

To resume work, return to **Products**, choose **Draft** or **Validated**, and use **Edit** on the specification.
The list also provides **Validate** for drafts and a confirmed **Delete** action. Deleting a draft removes it
permanently.

When leaving the editor with unsaved changes, the dialog offers **Stay and continue editing**, discarding the changes, or saving
them: **Leave and save draft** for a new specification, available once the required general information and product
details are complete, or **Leave and save changes** for one that has already been saved.

![Product specification General Info with image](images/user/ug-19-general-info.png)

![Key features and business benefits in Product details](images/user/ug-19-product-details-features.png)

![Key feature dialog with icon selection](images/user/ug-19-key-feature.png)

![Linking a validated service specification](images/user/ug-20-linked-specs.png)

![FAQs step](images/user/ug-20-faqs.png)

![Saved product specification with the option to validate it now](images/user/ug-20-save-dialog.png)

### Configuration options

Product, service, and resource specifications use the configuration-option editor. In a product specification, these
options determine what customers can configure and what providers can use to define standard or flexible pricing.

Select **Add configuration option** and complete:

| Field | What to provide |
| --- | --- |
| Name | Required option name, up to 100 characters. |
| Type | String, Number, Number range, or Boolean. |
| Description | Explanation of the option and its meaning. |
| Is this configuration optional? | Choose whether customers can disable the option. |
| Values | The permitted values or range, according to the type. |

For **String**, enter each permitted choice and select **Add value**. For **Number**, supply a number and unit for each
choice. For **Number range**, provide **From**, **To**, and a unit, then add the range. For **Boolean**, set the default
value with the **Default value is true** control.

Select **Save configuration option** to add it to the specification. Use the option's row menu to edit or delete it.

For example, a product can define a “Storage” number range from 10 to 1,000 GB, a “Support” string option with Standard
and Premium values, and an optional backup feature. An offer can then use these options in a configuration profile or
price components.

![Configuration option editor with a number range](images/user/ug-21-configuration-option.png)

![Configuration options of a product specification](images/user/ug-21-configuration-options-list.png)

### Compliance verification

Use the product specification's **Compliance profile** step to provide evidence for the verification service:

1. Select **Self attestation** to download the template.
2. Complete the document and upload it under **Upload self attestation**.
3. Add supporting compliance documents under **Additional attachments**, and wait for uploads to finish.
4. Select **Request validation**. Until a validation has been requested, the step shows a warning that compliance
   validation is required before the product can be published. **Request validation** is available in the **Compliance profile** step, both while creating the
   specification and when editing it, once a self-attestation has been uploaded. The marketplace saves the current
   data before opening the request.
5. Review the evidence that will be submitted and the organization information.
6. Check the organization name, VAT identifier, address, country, website, and email. Complete the organization profile
   first if the dialog identifies missing information.
7. Select **Request validation** in the dialog to submit the request.

While the compliance service processes a request, the step shows **Validation already requested**, with the request
date, and a new request cannot be sent until it finishes. The step also displays the current **Compliance level** of
the specification.

After assessment, the offer's **Compliance** tab displays the certification level and available evidence. The displayed
levels include No level, Baseline, Professional, and Professional+.

![Compliance profile with self-attestation and additional attachments](images/user/ug-22-compliance-profile.png)

![Request Validation dialog with evidence and organization information](images/user/ug-22-request-validation.png)

### Dataspace configuration

When the marketplace is integrated with a data space, product specifications include a **Dataspace configuration**
step, and DSP-compatible products and offers include additional settings. The
[Data Space Integration Guide](dataspace-guide.md) explains how the data space connector uses this information and
includes complete examples.

**Credentials and policies.** In **Dataspace configuration**, select **Add dataspace configuration** to add the
information that controls access to the service. Enter a name and an optional description, choose the type, paste
its JSON value, and select **Add JSON** and **Save configuration option**:

- **Credentials configuration**: the verifiable credential and claims that the customer's users need, for example an
  `OperatorCredential` with the `OPERATOR` role. When an order is completed, the customer organization is registered
  as a trusted issuer of that credential.
- **Authorization policy**: an ODRL policy that controls access to the service, registered when an order is completed.

Without DSP, this step is optional.

![Dataspace configuration dialog with a credentials configuration](images/user/ug-23-credentials-configuration.png)

**DSP-compatible products.** Where DSP integration is enabled, **General Info** includes the **DSP compatible**
option. Select it when the service is offered through the Dataspace Protocol, so that other connectors can find it in
your connector's catalog, negotiate a contract, and start a transfer. The **Dataspace configuration** step then
becomes required and includes a **DSP configuration** section:

- Add at least one endpoint where the service can be negotiated, with its **Name**, **Endpoint URL**, and
  **Description**, and select **Add endpoint**.
- Enter the **Upstream address** of the service that serves the data, and choose the **Transfer type**
  (`HttpData-PULL` or `HttpData-PUSH`). Optionally, enter a **Transfer path** to append to the endpoint returned to
  the consumer.
- Complete **Target specification**, **Service configuration**, **Credentials config**, and **Policy config** with
  valid JSON.

![DSP compatible option in General Info](images/user/ug-23-dsp-compatible.png)

![Dataspace configuration step of a DSP-compatible product](images/user/ug-23-dsp-configuration.png)

**Contract definition of offers.** For offers based on a DSP-compatible product specification, a **Contract
definition** step appears after **Terms & Conditions**. Select **DSP contract definition** and provide:

- **Access policy**: ODRL policy that controls who can see the offer in your connector's catalog.
- **Contract policy**: ODRL policy that controls who can negotiate a contract for the offer.

![Contract definition step of a DSP offer](images/user/ug-23-contract-definition.png)

### Pay per use metrics

Open **My Offerings** → **Pay per use metrics** and select **New pay per use metric**.

1. In **General Info**, enter a name that is unique for your provider and an optional Markdown description, and select
   **Continue**.
2. In **Metrics**, select **Create new metric**. Enter the metric's name and optional description, then select **Save metric**.
3. Add the other measurements needed by the service. At least one metric is required.
4. Select **Save and create**, or **Save changes** when editing. The dialog confirms that the pay per use metric has been
   saved as a draft and asks whether to validate it now.
5. Choose **Validate pay per use metric** to make it available to usage-based price components, or **Later** to keep it
   as a draft and validate it from the list.

Use **Edit** to update a specification; when editing, **Save and continue** stores the changes of each step. The
**Draft**, **Validated**, and **Deleted** tabs organize the list. A draft can be deleted permanently. Before deleting
a validated metric specification, remove its use from active offers; the confirmation dialog identifies offers that
still use it.

When leaving the form with changes, choose **Stay and continue editing**, **Discard changes**, or
**Leave and save draft**. Saving a draft requires the general information and at least one metric.

For example, define a usage specification for a storage service with a “Transferred GB” metric, then select that
specification and metric in the offer's usage price component.

![Pay per use metrics list with the actions menu](images/user/ug-24-usage-list.png)

![Metrics step of a pay per use metric](images/user/ug-24-usage-metrics.png)

![Saved pay per use metric with the option to validate it now](images/user/ug-24-usage-saved-dialog.png)

### Manage Product Offerings

Open **My Offerings** → **Product offers** and select **New product offer**. First prepare a validated product
specification, which you will select in the offer.

The offer editor uses **General Info**, **Category**, **Terms & Conditions**, **Selling model**, and
**Integration model**. For DSP-enabled products, it also includes **Contract definition**. Use
**Save and continue** and **Previous step** to move between steps. The step indicators show progress and required
information to complete.

Selecting **Save and continue** on **General Info** creates the offer as a draft. From then on, each
**Save and continue** stores the changes of the current step, so you can leave the editor at any point and resume the
offer later from the **Draft** tab.

**General Info** contains:

| Field | What to provide |
| --- | --- |
| Name | Required offer name, up to 100 characters. |
| Product Specifications | Select a validated product specification. |
| Catalogue | Select your catalogue when catalogue management is enabled. |
| Marketplace-specific selection | Complete any required additional selector configured by the marketplace. |
| Product overview | Optional short description, up to 300 characters. |

The product specification supplies the detailed product presentation and configuration options. The product
specification and the catalogue cannot be changed once the offer has been saved, so check them before leaving
**General Info**. The product specification selector also offers a shortcut to create a new product specification.

In **Category**, select a required root category and, where appropriate, its subcategory. Add up to five **Tags** to
help describe the offer: type a tag and press Enter. Each tag can contain up to 20 characters; remove a tag with its
remove control. Complete any additional fields presented for the marketplace's categories.

In **Terms & Conditions**, write or paste the terms using the Markdown editor. You can also attach terms documents
with **Browse files**. The selector accepts PDF and Word documents and displays a 5 MB limit. Review the listed files
and remove any that should not be included.

Continue with the [selling model and its price plans](#price-plans) and the
[integration model](#procurement-and-external-billing).

![Offer General Info](images/user/ug-25-offer-general.png)

![Offer category, subcategory and tags](images/user/ug-25-offer-category.png)

![Offer Terms & Conditions text and documents](images/user/ug-25-offer-terms.png)

### Price plans

In the offer's **Selling model** step, choose how customers can buy the offer:

| Selling model | Customer workflow |
| --- | --- |
| Request for quote | Customers request a quote based on their requirements and negotiate a proposal with the provider. Public prices are not needed. |
| Online procurement | Customers select a priced plan, configure the offer, and purchase it directly online. |

In both cases you describe one or more price plans. All the price plans of an offer use the same selling model: to
switch to the other model, first delete the price plans already added.

Offers saved with free pricing in earlier versions keep it when edited. To offer a free plan, use the **Free Plan**
switch of an online procurement price plan.

For **Request for quote**, select **Add price plan**, enter a required name and an optional description, and select
**Save price plan**. Add at least one price plan. The description can contain up to 300 characters and should explain the
scope of the tailored service.

For **Online procurement**, select **Add price plan** and choose its pricing model:

- **Standard plan**: a plan with a predefined configuration profile. Choose the values included in this plan from the
  product specification's configuration options.
- **Flex plan**: a plan whose options customers can configure. Price components can be linked to the selected values
  or ranges.

Standard plans are available for product specifications with configuration options. A Flex plan can also contain
charges that apply independently of a particular option.

For an online procurement price plan:

1. Enter a required **Name** and **Description**. The name can contain up to 100 characters and the description up to 300.
2. Review **Relevant Configuration Options**. Use **Choose Options** to control which options and values are available
   in the plan. For a range, set its available lower and upper bounds within the specification's range.
3. For a Standard plan, use **Set configuration profile** to choose the included value for each option and save the profile.
4. Select the plan's **Currency**: EURO, US DOLLAR, or POUND. All its price components use that currency.
5. Add at least one [price component](#price-components-and-tiers), or turn on **Free Plan**.
6. Select **Save price plan** to return to the list.

**Free Plan** makes the plan cost €0: the marketplace stores it as a single one-time charge of 0 EUR, and the price
component controls are disabled while it is on. To add price components again, turn **Free Plan** off. The switch can
only be turned on when the plan has no price components, so remove them first. In the price plan list, the **Online
payment** column shows *Free Plan* for these plans.

A predefined configuration profile and per-plan option restrictions are alternative ways to define the configuration.
Use the profile controls for a predefined configuration, or **Choose Options** to restrict the customer's choices.
Values already used by a price component remain available to that component.

Use the plan's actions menu to **Edit** or **Delete** it. The plans are stored with the offer on the next
**Save and continue**.

![Selling model step with the request for quote and online procurement options](images/user/ug-26-price-plans-step.png)

![Standard or Flex pricing model selection](images/user/ug-26-plan-type.png)

![Online procurement price plans](images/user/ug-26-price-plans-list.png)

![Paid price plan editor](images/user/ug-27-plan-editor.png)

![Choose Options dialog](images/user/ug-27-choose-options.png)

![Set configuration profile dialog of a Standard plan](images/user/ug-27-configuration-profile.png)

### Price components and tiers

Select **Add price component** inside an online procurement price plan. Enter a name, optional description, and a
**Base price** of at least 0.01, then select the **Price type**. For a plan that costs nothing, use **Free Plan**
instead of a zero-priced component.

| Price type | Additional settings |
| --- | --- |
| One time | A single charge. |
| Recurring | Select a Daily, Weekly, Monthly, or Yearly charging period. |
| Recurring-prepaid | Select the period for the prepaid recurring charge. |
| Usage | Select a validated **Usage specification** and one of its **Metric** values. If none is available, use **Create metrics** to open the pay per use metrics in a new tab. |

For a Flex plan, optionally link the component to a **Configuration option**. For an option with individual choices,
select the **Value** to which the component applies. For a numeric range, define its price tiers.

To include a discount, enable **Include a discount**, enter its amount, and choose **Percentage (%)** or **Fixed amount**.
Provide the duration and duration unit. Review the final price where the form displays it.

Select **Save price component**. Use the component's actions menu to edit or delete it.

**Range-based tiers.** Select a range configuration option in a Flex component and add tiers in **Tier list**:

1. Set the tier's **Min.** and **Max.** within the product option's range, using the fields or sliders.
2. Enter the **Price** and **Price type**.
3. Complete the recurring period or usage specification/metric if required by that type.
4. Optionally give the tier a name and description and include a discount.
5. Select **Save tier** and repeat for the remaining ranges.
6. Cover the complete configuration range with valid tiers, then select **Save price component**.

The editor identifies uncovered ranges and invalid intervals. Review the tier table before saving the component and
then save the price plan.

![Recurring price component with a discount](images/user/ug-28-price-component.png)

![Tier form for a range configuration option](images/user/ug-29-tier-form.png)

![Tier list covering the configuration range](images/user/ug-29-tiers.png)

### Procurement and external billing

In **Integration model**, choose the **Level of integration** of your payment and delivery systems:

| Level of integration | Workflow |
| --- | --- |
| Fully manual - Offline payment and manual service delivery (notification only) | The provider manages payment and delivers the service manually after being notified. |
| Hybrid approach - Online payments but manual service delivery (notification only) | Payment uses the connected payment service; the provider is notified and delivers the service. |
| Fully integrated - Online payments and service delivery automation (through API) | Payment and service delivery use the automated flow through the provider's API. |

To use online payment, first register with the payment gateway through your payment-provider account. The form
provides **Check the payment gateway here** when the provider portal is available. You can also open **Profile** →
**Payment dashboard**.

Under **Billing engine selection**, the marketplace calculates the billing value internally from the price model by
default. If you have an external billing engine available as a REST API, select **I have a billing calculation
endpoint** and enter its **External billing engine URL**. Use the service endpoint supplied for that offer's billing
integration.

![Levels of integration](images/user/ug-30-procurement-modes.png)

![Fully integrated level with an external billing engine](images/user/ug-30-procurement.png)

### Preview, drafts, and publication

Use **Preview** in the offer editor to inspect **Product details** and **Card preview**. Check the product presentation,
pricing information, categories, and compliance content before saving.

On the final step, select **Preview and finish**. The editor checks that every step is complete and opens the
preview of the offer, with the final actions:

- **Publish** stores the last changes and publishes the offer. It is available when the offer has a name, a product
  specification, a category, and a payment and service delivery mode and, when the marketplace applies launch
  validation, when the marketplace confirms that the offer meets the publication requirements. Otherwise the preview
  explains why it cannot be published yet. If the publication fails, the offer is kept as a draft.
- **Save as draft** stores the last changes and keeps the offer in **Draft** to publish it later.
- **Save changes** replaces both actions when editing an offer that is already published.
- **Back to edit** returns to the editor.

Manage public availability from **Product offers**:

| Tab | Available work |
| --- | --- |
| Draft | Complete or edit offers and publish those marked **Ready to be published**. |
| Published | Edit, duplicate, or unpublish an offer. |
| Retired | Review unpublished offers and publish them again when ready. |
| Deleted | Review archived offers. |

To publish a saved offer, open its row's actions menu and select **Publish**. A complete offer includes its product,
category, and payment and service delivery details. Use **Edit** to finish an offer marked **Not completed**.

When the marketplace applies launch validation, draft and retired offers that do not meet the publication requirements
are marked **Not publishable**. Select **See why** to open **Why can't I publish?**, which lists the problems grouped
by the offering, the product specification, its compliance verifiable credential, the seller organization, and the
launch validation itself; for example, a missing category, a missing product image, an expired or incorrectly signed
compliance credential, or a seller organization without a country. Fix the problems and use **Refresh** to check
the offer again.

![Draft offers marked Not publishable, with the See why action](images/user/ug-32-not-publishable.png)

![Why can't I publish? dialog listing the problems of an offer](images/user/ug-32-launch-reasons.png)

Use **Unpublish** to withdraw a published offer from sale. **Duplicate** creates a draft based on a published offer;
review and edit it before publication. Use **Delete** and confirm the dialog to remove an offer: a draft is deleted
permanently together with its price plans, while a retired offer is archived in **Deleted**.

When leaving the offer editor with unsaved changes, choose **Continue editing**, **Discard changes**, or
**Leave and save draft**. Saving a draft requires an offer name, a selected product specification, and, for a new offer,
a catalogue where the catalogue selector is required. Return through **Draft** to finish the offer.

![Offer preview, Product details tab](images/user/ug-31-preview-details.png)

![Offer preview, Card preview tab](images/user/ug-31-preview-card.png)

![Final preview with the Save as draft and Publish actions](images/user/ug-31-confirm-publish.png)

![Product offers list with tabs and the actions menu of a published offer](images/user/ug-32-offers-actions.png)

![Draft offers ready to be published](images/user/ug-32-offers-draft.png)

### Manage Received Orders

Open **Product Orders** → **Product Orders** → **As Provider**. Filter by action or status and open an order's details
to review the customer, billing contact, and requested items.

For order items handled through manual procurement, use the available item actions to progress fulfillment:

1. Acknowledge a new item or cancel it.
2. Move an acknowledged item to **inProgress** when processing starts.
3. Complete an item in progress, or mark it **failed** when fulfillment fails.
4. Review and confirm the requested state change in the confirmation dialog.

Use **Order Notes** to discuss requirements and progress with the customer. The order action identifies whether the
request acquires a product, changes its configuration, or terminates a subscription.

Open **Product Orders** → **Invoices** → **As Provider** to review customer invoices. You can inspect their applied
billing rates, download an invoice, and edit its invoice number with the row's edit/save actions.

![Provider product orders list](images/user/ug-33-orders-provider.png)

![Provider order details with item actions](images/user/ug-33-order-details.png)

![Order item state change confirmation](images/user/ug-33-confirm-action.png)

![Order notes](images/user/ug-33-order-notes.png)

## Quotes

Quotes support services whose scope and price need to be agreed with the customer. When enabled, the user menu's
**Quotes** entry opens the **Tailored offerings Dashboard**, with **As Customer** and **As Provider** views.

### Request a tailored offer

1. Open a tailored offer's detail page and select **Request for a quote**.
2. In **Request Quote**, review the product and provider.
3. Enter **Message / Requirements**, with at least 10 characters, explaining the scope, configuration, quantities, or
   questions the provider should consider.
4. Set the required **Request Date** for the quote.
5. Select **Send Request** and close the confirmation.
6. Open **Quotes** → **As Customer** to follow the request.

Use **Filter by status** to find a request and **Refresh** to reload the dashboard. The rows identify the request date,
other party, product, and current status.

![Request Quote form](images/user/ug-34-request-quote.png)

![Tailored offerings dashboard, As Customer](images/user/ug-34-quotes-customer.png)

### Negotiate and accept a proposal

Open a request's **Details** to review the participants, request, dates, state, and attachments. The dialog explains the
current stage and available actions. Use **Chat** to exchange messages with the other party; messages remain associated
with the quote.

The tailored-offer workflow is:

1. The provider opens **Quotes** → **As Provider**, reviews the request, and sets an **Expected Date** for delivering
   the proposal.
2. The provider selects **Accept Quote** and confirms to begin preparing the proposal.
3. The provider uploads the proposal as a PDF attachment, up to 10 MB. The submitted proposal becomes available to the customer.
4. The customer opens **Details**, downloads the proposal, and uses **Chat** to discuss it.
5. The customer selects **Accept Quote** and confirms when satisfied with the proposal. The available **Cancel Quote**
   action can end the negotiation instead.
6. After acceptance, the provider uses **Create Offer** to prepare the agreed customer-specific offer.

The dashboard describes the successive stages as request sent/received, request accepted, offering submitted,
and offering accepted. Use the state explanation in **Details** to see the next action for your role.

![Tailored offerings dashboard, As Provider](images/user/ug-35-quotes-provider.png)

![Quote accepted by the provider with expected date and PDF upload](images/user/ug-35-provider-accepted.png)

![Proposal submitted to the customer](images/user/ug-35-proposal-uploaded.png)

![Customer accepting the proposal](images/user/ug-35-customer-accept-action.png)

![Quote chat](images/user/ug-35-chat.png)

### Create the agreed customer-specific offer

As the provider, open the accepted quote's **Details** and select **Create Offer**. The marketplace opens
**New customer-specific offer**, which uses the same editor as other offers. The general information, category, and
terms are taken from the quoted offer, so the editor only contains the steps **Party info**, **Selling model**, and
**Integration model**.

1. In **Party info**, select the customer organization the offer is exclusively created for. Use the search box to
   find it. The offer will not be purchasable by other customers.
2. In **Selling model**, the offer uses **Online procurement**. Select **Add price plan**, choose the Standard or Flex
   pricing model, and define the agreed plan with its name, description, configuration profile or options, and
   [price components](#price-components-and-tiers), including range-based tiers.
3. In **Integration model**, select the level of integration and any external billing connection.
4. Select **Create offer**.

Customer-specific offers are not published in the marketplace catalogue, so there is no preview or publication step.
The customer can then acquire the agreed offer through the marketplace's order process.

![Create Offer action of an accepted quote](images/user/ug-36-create-offer-action.png)

![Party info step of the customer-specific offer](images/user/ug-36-party.png)

![Agreed online procurement price plan of the customer-specific offer](images/user/ug-36-price-plans.png)

## Tenders

Tenders let a customer send a common request to several providers and compare their proposals. When enabled, open
**Tenders** from the user menu. The dashboard provides **As Buyer** and **As Provider** views.

### Create and submit a tender

In **As Buyer**, select **Create Tender**:

1. Enter the required **Tender Title** and select **Save**.
2. Set **Tender Start Date** and **Tender End Date**. Use the date fields or picker; the end date must follow the start date.
3. Upload the required **PDF Attachment** describing the request. The limit is 10 MB.
4. Select **Next: Select Providers**.
5. Narrow the provider candidates using **All Categories**, **Compliance Levels**, **Addressable Sectors**, **Country**,
   and **Integration Framework**. Use **Clear all** to reset these filters.
6. Select the providers to invite and choose **Save Providers List**.
7. Review **Already Invited Providers**. Add other providers or remove invitations as needed before submission.
8. Select **Submit Tender** and confirm **Finalize** to notify the invited providers.

Saving the title creates a tender you can continue preparing. Before submission, use **Edit** on the dashboard to
complete the tender, replace its request document, or adjust its provider list.

![Tender title, dates and PDF request](images/user/ug-37-create-tender.png)

![Provider selection with filters](images/user/ug-38-select-providers.png)

![Already invited providers](images/user/ug-38-invited-providers.png)

![Finalize tender confirmation](images/user/ug-38-submit-confirm.png)

### Follow responses and select an offer

In **As Buyer**, the dashboard shows the tender title, status, start and end dates, and request attachment. Expand a
submitted tender to see **Related Provider Quotes**, with each provider's state, attachments, chat, and details.

The tender's status progresses through **Not Yet Submitted**, **Invites Sent, Waiting Acceptance**, **Tender Started**,
and **Tender Closed**. Check its dates and current status before expecting provider proposals or selecting a response.

Use **Broadcast** on an expanded tender, or **Broadcast Message** in its details, to send the same message to all invited
providers. Use a provider quote's **Chat** for an individual conversation.

As an invited provider:

1. Open **Tenders** → **As Provider** and select **Details** on the request.
2. Review the customer request PDF and tender dates.
3. Set the expected proposal date when requested, then use **Accept Invite** to participate, or **Cancel Quote** to decline.
4. When the tender is open for proposals, upload the response PDF using the attachment control in **Details**.
5. Follow the request's state and use **Chat** for clarifications with the customer.

After the tender closes, the buyer can review the proposals, open the chosen provider quote, and select **Accept Quote**.
Confirming the selection accepts that proposal and rejects the other provider offers in the tender. The selected provider
can then use **Create Offer** to prepare the customer-specific offer.

Use **Cancel Tender** in the tender's details to cancel the tender and its related requests; review the confirmation
before proceeding.

![Buyer tender dashboard with related provider quotes](images/user/ug-39-tender-expanded.png)

![Provider tenders dashboard](images/user/ug-39-tenders-provider.png)

![Tender invitation details with Accept Invite](images/user/ug-39-provider-invite-actions.png)

## Analytics and support

When **Analytics** is available in the user menu, open it to view the **Analytics Dashboard**. Its **Business Insights**
tab presents the configured marketplace business dashboard, and **Usage Monitor** presents platform usage monitoring.
Use each dashboard's own controls to explore its data. **Open Superset** opens the reporting service in a separate tab
where available. A tab shows **No dashboard configured** until the operator configures its dashboard; see the
[Administrator Guide](admin-guide.md).

![Analytics dashboard with Business Insights and Usage Monitor tabs](images/user/ug-40-analytics.png)

Select **Blog** in the header to read published articles. Open an article to read its full content.

For questions about a service, open the provider's page from the offer details or its catalogue. Use the provider's
**Support & Contact** information to contact the organization.
