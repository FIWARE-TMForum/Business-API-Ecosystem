# Data Space Integration Guide

The Business API Ecosystem can act as the marketplace of a data space built with the
[FIWARE Data Space Connector](https://github.com/FIWARE/data-space-connector). In this setup, providers use the
marketplace to describe the data services that their connector exposes, and to publish them with the access and usage
policies that apply. Customers acquire them through the marketplace, and the connectors of both parties use the
contracted information to grant and control access.

This guide explains how the data space integration is enabled, which information providers enter in the marketplace,
how it is stored, and how the connector uses it.

## How the integration works

The marketplace does not call the connector directly. All the information is stored in the
[TM Forum APIs](https://github.com/FIWARE/tmforum-api), as attributes and characteristics of organizations, product
specifications, and product offerings. The components of the connector read the TM Forum entities and react to their
events:

| Connector component | Use of the marketplace information |
| --- | --- |
| [Contract Management](https://github.com/FIWARE/contract-management) | Listens to TM Forum events. When a product order is completed, it registers the customer organization in the provider's Trusted Issuers List with the credentials and claims defined in the product specification, and registers the product's authorization policies in the ODRL Policy Administration Point. |
| Dataspace Protocol (DSP) controller | Publishes DSP-compatible product offerings in the DSP catalog of the connector, applies their access and contract policies during catalog requests and contract negotiation, and provisions the transfer to the data service. |
| Verifier, Trusted Issuers List, and ODRL Policy Administration Point | Authenticate the consumer with verifiable credentials and enforce the registered policies when the data service is accessed. |

The marketplace information is organized in three places:

| Where | Information | Feature |
| --- | --- | --- |
| Organization profile | Contract management connection of the organization. | Data space |
| Product specification | Credentials configuration and authorization policies required to access the service. | Data space |
| Product specification | DSP endpoints, upstream address, transfer settings, target, service configuration, credentials, and policy. | Data space and DSP |
| Product offering | DSP contract definition with access and contract policies. | Data space and DSP |

## Enabling the integration

The integration is controlled by two marketplace features:

| Feature | Configuration key | Environment variable | Default | Effect |
| --- | --- | --- | --- | --- |
| Data space | `dataSpaceEnabled` | `BAE_LP_DATASPACE_ENABLED` | `true` | Shows the contract management fields in the organization profile and the **Dataspace configuration** step in product specifications. |
| DSP | `dspEnabled` | `BAE_LP_DSP_ENABLED` | `false` | Adds the **DSP compatible** option and the DSP configuration to product specifications, and the **Contract definition** step to offerings. It requires **Data space** to be enabled too. |

Marketplace administrators can change them in **Administration → Features**: switch on **Data space** and **DSP**,
select **Save**, and reload the marketplace. Values saved there take precedence over the environment variables.

![Data space and DSP switches in Administration → Features](images/dataspace/ds-features.png)

Before enabling the features, deploy the provider connectors and make sure that their TM Forum APIs are the ones used
by the marketplace, or are synchronized with them.

> **Note:** Disabling a feature hides its fields, but does not delete the information already stored. However, saving
> an organization profile while **Data space** is disabled removes its contract management information, and editing a
> DSP-compatible product specification while **DSP** is disabled removes its DSP configuration. Avoid editing these
> entities while the features are disabled.

## Organization profile

With **Data space** enabled, the organization profile includes the connection to the organization's contract
management service. Organization administrators edit it under **Company information** in **Profile → Company settings** during an
organization session:

| Field | Information to provide |
| --- | --- |
| Contract Management Address | URL of the organization's contract management service. |
| Contract Management Client ID | Client ID that identifies the marketplace in the contract management service. |
| Contract Management Scopes | Scopes requested for that client. Enter multiple scopes separated by commas, for example `external-marketplace, another-scope`. |

Select **Save changes** to save the profile. Use the connection details supplied by the operator of your connector.

![Organization profile with the contract management address, client ID, and scopes](images/dataspace/ds-org-contract-management.png)

The values are stored as a `contractManagement` characteristic of the organization in the TM Forum Party API. The
characteristic is only stored when at least one of the fields has a value:

```json
"partyCharacteristic": [
  {
    "name": "contractManagement",
    "value": {
      "address": "https://contract-management.atlascloud.eu",
      "clientId": "bae-marketplace",
      "scope": ["external-marketplace"]
    }
  }
]
```

## Product specifications

Providers create product specifications in **My Offerings → Product specifications**. With **Data space** enabled,
the form includes a **Dataspace configuration** step after **Configuration options**. Without DSP, the step is
optional.

### Credentials configuration and authorization policies

In **Dataspace configuration**, select **Add dataspace configuration** to add a characteristic. Give it a name and
an optional description, choose its type, enter its JSON value, and select **Add JSON** and
**Save configuration option**. Two types are available:

| Type | Purpose |
| --- | --- |
| Credentials configuration | The verifiable credential, and the claims within it, that the customer's users need to access the service. When an order for the product is completed, Contract Management registers the customer organization as a trusted issuer of that credential and those claims. |
| Authorization policy | An ODRL policy that controls access to the data service. When an order is completed, Contract Management registers it in the ODRL Policy Administration Point. |

![Dataspace configuration dialog with a credentials configuration](images/dataspace/ds-credentials-configuration.png)

A credentials configuration identifies the credential type and the claims accepted, for example users with the
`OPERATOR` role for the provider:

```json
{
  "credentialsType": "OperatorCredential",
  "claims": [
    {
      "name": "roles",
      "path": "$.roles[?(@.target==\"did:web:atlascloud.eu\")].names[*]",
      "allowedValues": ["OPERATOR"]
    }
  ]
}
```

An authorization policy is an ODRL policy. The following one allows users with an `OperatorCredential` and the
`OPERATOR` role to read the NGSI-LD entities of the service:

```json
{
  "@context": {"odrl": "http://www.w3.org/ns/odrl/2/"},
  "@type": "odrl:Policy",
  "odrl:uid": "https://atlascloud.eu/policy/fleet-telemetry-read",
  "odrl:permission": {
    "odrl:assigner": "did:web:atlascloud.eu",
    "odrl:target": {
      "@type": "odrl:AssetCollection",
      "odrl:source": "urn:asset",
      "odrl:refinement": [
        {"@type": "odrl:Constraint", "odrl:leftOperand": "http:path", "odrl:operator": "http:isInPath", "odrl:rightOperand": "/ngsi-ld/v1/entities"}
      ]
    },
    "odrl:assignee": {
      "@type": "odrl:PartyCollection",
      "odrl:source": "urn:user",
      "odrl:refinement": {
        "@type": "odrl:LogicalConstraint",
        "odrl:and": [
          {"odrl:leftOperand": "vc:role", "odrl:operator": "odrl:hasPart", "odrl:rightOperand": {"@value": "OPERATOR", "@type": "xsd:string"}},
          {"odrl:leftOperand": "vc:type", "odrl:operator": "odrl:hasPart", "odrl:rightOperand": {"@value": "OperatorCredential", "@type": "xsd:string"}}
        ]
      }
    },
    "odrl:action": "odrl:read"
  }
}
```

The characteristics are stored with the value types `credentialsConfiguration` and `authorizationPolicy` and the
`@schemaLocation` of the corresponding Contract Management schemas:
[credentials configuration](https://raw.githubusercontent.com/FIWARE/contract-management/refs/heads/main/schemas/credentials/credentialConfigCharacteristic.json)
and [authorization policy](https://raw.githubusercontent.com/FIWARE/contract-management/refs/heads/policy-support/schemas/odrl/policyCharacteristic.json).

(dsp-compatible-products)=
### DSP-compatible products

With **DSP** enabled, the **General Info** step of the product specification includes the **DSP compatible** option.
Select it for products whose data service is offered through the
[Dataspace Protocol](https://docs.internationaldataspaces.org/ids-knowledgebase/dataspace-protocol), so that other
connectors can find it in the provider's DSP catalog, negotiate a contract, and start a transfer.

![DSP compatible option in the General Info step of a product specification](images/dataspace/ds-dsp-compatible.png)

For a DSP-compatible product, the **Dataspace configuration** step is required and includes a **DSP configuration**
section:

| Field | Description |
| --- | --- |
| Endpoints | At least one endpoint, with a **Name**, the **Endpoint URL**, and a **Description**. Enter the DSP addresses where the service can be negotiated, for example one for DCP and another one for OID4VC. Select **Add endpoint** to add each one. |
| Upstream address | Required. Address of the upstream service that serves the data, as reachable from the connector, for example `data-service-scorpio:9090`. |
| Transfer type | Required. `HttpData-PULL` or `HttpData-PUSH`. The current connector supports `HttpData-PULL`. |
| Transfer path | Optional. Path appended to the transfer endpoint returned to the consumer, so that it receives a ready-to-use URL, for example `/ngsi-ld/v1/entities`. |
| Target specification | Required JSON. ODRL target that describes the offered service, used when access is provided through OID4VC. |
| Service configuration | Required JSON. Configuration used by the connector's credentials configuration service when it provisions transfers through OID4VC. |
| Credentials config | Required JSON. Credential and claims required to access the service, with the same format as a credentials configuration. |
| Policy config | Required JSON. ODRL authorization policy for the service, with the same format as an authorization policy. |

The JSON fields must contain valid JSON before the step can be completed.

![Dataspace configuration step of a DSP-compatible product, with a credentials configuration characteristic and the DSP configuration](images/dataspace/ds-product-dataspace-step.png)

Examples of the target specification and the service configuration:

```json
{
  "@type": "odrl:AssetCollection",
  "odrl:refinement": [
    {"@type": "odrl:Constraint", "odrl:leftOperand": "http:path", "odrl:operator": "http:isInPath", "odrl:rightOperand": "/*/ngsi-ld/v1/entities"}
  ]
}
```

```json
{
  "defaultOidcScope": "openid",
  "authorizationType": "DEEPLINK",
  "oidcScopes": {
    "openid": {
      "credentials": [
        {
          "type": "OperatorCredential",
          "trustedParticipantsLists": ["https://tir.dataspace.eu"],
          "trustedIssuersLists": ["https://til.atlascloud.eu"],
          "jwtInclusion": {"enabled": true, "fullInclusion": true}
        }
      ]
    }
  }
}
```

When the specification is saved, the marketplace assigns it an `externalId`, which identifies the asset in the DSP
catalog, and stores the DSP configuration as characteristics:

| Characteristic `valueType` | Field |
| --- | --- |
| `endpointUrl` | One per endpoint; the name and description of the endpoint are the characteristic's name and description. |
| `upstreamAddress` | Upstream address. |
| `transferType` | Transfer type. |
| `transferPath` | Transfer path, when provided. |
| `targetSpecification` | Target specification. |
| `serviceConfiguration` | Service configuration. |
| `credentialsConfig` | Credentials config. |
| `authorizationPolicy` | Policy config. |

Once a specification has an `externalId`, the form treats it as DSP compatible when it is edited again.

## Product offerings

With **DSP** enabled, offerings based on a DSP-compatible product specification include a **Contract definition**
step between **Terms & Conditions** and **Kind of offer**. Select **DSP contract definition** to attach the policies
that the connector applies to the offering:

| Field | Purpose |
| --- | --- |
| Access policy | ODRL policy that controls who can see the offering in the provider's DSP catalog. Consumers that do not fulfil it do not find the offering. |
| Contract policy | ODRL policy that controls who can negotiate a contract for the offering. A consumer can see the offering but cannot negotiate it if it does not fulfil this policy. |

Both fields are required and must contain valid JSON.

![Contract definition step of an offering with the access and contract policies](images/dataspace/ds-contract-definition.png)

For example, an access policy that only shows the offering to full members of the data space, and a contract policy
that only allows negotiation on weekdays:

```json
{
  "@context": {"odrl": "http://www.w3.org/ns/odrl/2/", "dspace": "https://w3id.org/dspace/v0.8/"},
  "@type": "odrl:Offer",
  "odrl:permission": [
    {
      "odrl:action": "odrl:use",
      "odrl:constraint": [
        {"odrl:leftOperand": "dspace:membershipType", "odrl:operator": "odrl:eq", "odrl:rightOperand": "FullMember"}
      ]
    }
  ]
}
```

```json
{
  "@context": {"odrl": "http://www.w3.org/ns/odrl/2/"},
  "@type": "odrl:Offer",
  "odrl:permission": [
    {
      "odrl:action": "odrl:use",
      "odrl:constraint": [
        {"odrl:leftOperand": "odrl:dayOfWeek", "odrl:operator": "odrl:lt", "odrl:rightOperand": 6}
      ]
    }
  ]
}
```

The connector evaluates these policies after verifying the credentials of the consumer's connector. The contract
definition is stored as a product offering term, and the offering receives an `externalId`:

```json
"productOfferingTerm": [
  {
    "name": "edc:contractDefinition",
    "accessPolicy": { "...": "..." },
    "contractPolicy": { "...": "..." },
    "@schemaLocation": "https://raw.githubusercontent.com/wistefan/edc-dsc/refs/heads/init/schemas/contract-definition.json"
  }
]
```

The rest of the offering, including its kind of offer, price plans, and payment and service delivery mode, is configured as for any other offering.

## Acquiring and using a data service

Customers find dataspace products in the marketplace like any other product, and acquire them through the usual
purchase or quote flows. The data space connectors take part as follows:

1. The customer acquires the offering, and the product order is completed in the TM Forum API.
2. The provider's Contract Management registers the customer organization in the Trusted Issuers List with the
   credentials configuration of the product, and registers its authorization policies.
3. The customer's organization issues the required credentials, such as an `OperatorCredential` with the `OPERATOR`
   role, to its users or applications.
4. The users or applications access the data service through the provider's connector, which verifies their
   credentials and enforces the policies.

For DSP-compatible offerings, the consumer's connector can also use the Dataspace Protocol:

1. Request the provider's DSP catalog. The offerings are listed according to their access policy.
2. Negotiate a contract for an offering. The negotiation is accepted according to its contract policy and results in a
   contract agreement.
3. Start a transfer process with the agreement, using the `HttpData-PULL` transfer type.
4. Retrieve the endpoint and the access token of the transfer, and use them to access the data. The endpoint points
   to the upstream address, with the transfer path appended.

The detailed requests are described in the
[DSP integration guide](https://github.com/FIWARE/data-space-connector/blob/main/doc/DSP_INTEGRATION.md) of the
FIWARE Data Space Connector.

## References

- [FIWARE Data Space Connector](https://github.com/FIWARE/data-space-connector) and its
  [DSP integration guide](https://github.com/FIWARE/data-space-connector/blob/main/doc/DSP_INTEGRATION.md)
- [FIWARE Contract Management](https://github.com/FIWARE/contract-management)
- [FIWARE TM Forum APIs](https://github.com/FIWARE/tmforum-api)
- [IDSA Dataspace Protocol](https://docs.internationaldataspaces.org/ids-knowledgebase/dataspace-protocol)
- [ODRL Information Model](https://www.w3.org/TR/odrl-model/)
