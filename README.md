# Business API Ecosystem

[![](https://nexus.lab.fiware.org/repository/raw/public/badges/chapters/data-monetization.svg)](https://www.fiware.org/developers/catalogue/)
[![License badge](https://img.shields.io/github/license/FIWARE-TMForum/Business-API-Ecosystem.svg)](https://opensource.org/licenses/AGPL-3.0)
[![](https://img.shields.io/badge/tag-fiware-orange.svg?logo=stackoverflow)](http://stackoverflow.com/questions/tagged/fiware)
[![Support](https://img.shields.io/badge/support-askbot-yellowgreen.svg)](https://ask.fiware.org)
<br>
[![Documentation badge](https://img.shields.io/readthedocs/business-api-ecosystem.svg)](https://business-api-ecosystem.rtfd.io)
![Status](https://nexus.lab.fiware.org/static/badges/statuses/business-api.svg) [![CII Best Practices](https://bestpractices.coreinfrastructure.org/projects/4964/badge)](https://bestpractices.coreinfrastructure.org/projects/4964)

The Business API Ecosystem provides sellers the means for managing, publishing,
and generating revenue of their products, apps, data, and services. The Business
API Ecosystem enables the monetization of different kind of assets (both digital
and physical) across the whole service life cycle, from offer creation through
to charging, accounting and revenue settlement and sharing.

This project is part of [FIWARE](https://www.fiware.org/). For more information
check the FIWARE Catalogue entry for
[Data Publication and Monetization](https://github.com/Fiware/catalogue/tree/master/data-publication).

 | :books: [Documentation](https://business-api-ecosystem.rtfd.io/)  |  :dart: [Roadmap](https://github.com/FIWARE-TMForum/Business-API-Ecosystem/blob/master/roadmap.md)|
|---|---|

## Contents

-   [Background](#background)
    -   [Description](#description)
-   [Install](#install)
-   [Usage](#usage)
-   [API](#api)
-   [Testing](#testing)
-   [Advanced Topics](#advanced-topics)
-   [Quality Assurance](#quality-assurance)
-   [License](#license)

## Background

This is the main repository of the Business API Ecosystem. This project is part
of [FIWARE](https://www.fiware.org), and has been developed in collaboration
with the [TM Forum](https://www.tmforum.org/). Check also the
[FIWARE Catalogue entry for the Business API Ecosystem](https://github.com/FIWARE/catalogue/tree/master/data-publication)!

The Business API Ecosystem is not a single software repository, but it is
composed of different projects which work coordinate to provide the complete
functionality.

In particular, the Business API Ecosystem is made of the following components:

-   FIWARE implementation of the TM Forum APIs, backed by NGSI-LD.

    -   [TMForum APIs](https://github.com/FIWARE/tmforum-api)

-   Rating, Charging, and Billing backend.

    -   [Charging Backend](https://github.com/FIWARE-TMForum/business-ecosystem-charging-backend)

-   Authentication, API Orchestrator, and Web portal.
    -   [Logic Proxy](https://github.com/FIWARE-TMForum/business-ecosystem-logic-proxy)

<!-- stack-versions:start -->
### Component versions

The following versions are generated automatically from the first entry in [`stack.yaml`](stack.yaml) (`stacks[0]`, id `2026.10.20`):

| Component | Stack key | Version |
|---|---|---|
| Web frontend | `front` | `2.25.0` |
| Business Ecosystem Logic Proxy | `proxy` | `11.25.0` |
| Business Ecosystem Charging Backend | `charging` | `11.9.1` |
| TMForum APIs | `apis` | `1.15.1` |
<!-- stack-versions:end -->

Any feedback is highly welcome, including bugs, typos or things you think should
be included but aren't. To provide feedback you can use the general
[GitHub issues](https://github.com/FIWARE-TMForum/Business-API-Ecosystem/issues/new),
or provide it directly to the components using the
[Charging Backend Issues](https://github.com/FIWARE-TMForum/business-ecosystem-charging-backend/issues/new)
or
[Logic Proxy Issues](https://github.com/FIWARE-TMForum/business-ecosystem-logic-proxy/issues/new).

### Description

The Business API Ecosystem combines the FIWARE Business Framework with
[FIWARE's implementation of the TM Forum APIs](https://github.com/FIWARE/tmforum-api).
This component allows the monetization of different kind of assets
(both digital and physical) during the whole service life cycle, from offering
creation to its charging, accounting and revenue settlement and sharing. The
Business API Ecosystem exposes its complete functionality through TMForum
standard APIs; concretely, it includes the catalog management, ordering
management, inventory management, usage management, billing, customer, and party
APIs.

## Install

The instructions to install the Business API Ecosystem can be found at the
[Installation Guide](http://business-api-ecosystem.readthedocs.io/en/latest/installation-administration-guide.html).
You can install the software in two different ways:

-   Using Helm (recommended)
-   Using docker
-   Manually

## API

The TM Forum API implementation and its OpenAPI specifications are maintained in
[FIWARE/tmforum-api](https://github.com/FIWARE/tmforum-api). The specifications are
organized by API under [`api/tm-forum/`](https://github.com/FIWARE/tmforum-api/tree/main/api/tm-forum).
Select the release matching the `apis` version in [`stack.yaml`](stack.yaml).
See the [Configuration Guide](doc/configuration-guide.md#configuring-the-tmf-apis)
for the API base paths and their connection to the Logic Proxy and Charging Backend.

## Testing

### End-to-End tests

End-to-End tests are described in the
[Installation Guide](http://business-api-ecosystem.readthedocs.io/en/latest/installation-administration-guide.html#end-to-end-testing)

### Unit tests

The way of executing the unit tests is described in each of the components
repositories

## Advanced Topics

-   [Administrator Guide](doc/admin-guide.md)
-   [User Guide](doc/user-guide.md)
-   [Data Space Integration Guide](doc/dataspace-guide.md)
-   [Plugins Guide](doc/plugins-guide.md)
-   [Installation & Administration Guide](doc/installation-administration-guide.md)

You can also find this documentation on
[ReadTheDocs](http://business-api-ecosystem.readthedocs.io)

---

## License

Business-API-Ecosystem is licensed under [Affero General Public License (GPL)
version 3](./LICENSE).

### Are there any legal issues with AGPL 3.0? Is it safe for me to use?

There is absolutely no problem in using a product licensed under AGPL 3.0. Issues with GPL 
(or AGPL) licenses are mostly related with the fact that different people assign different 
interpretations on the meaning of the term “derivate work” used in these licenses. Due to this,
some people believe that there is a risk in just _using_ software under GPL or AGPL licenses
(even without _modifying_ it).

For the avoidance of doubt, the owners of this software licensed under an AGPL 3.0 license  
wish to make a clarifying public statement as follows:

> Please note that software derived as a result of modifying the source code of this
> software in order to fix a bug or incorporate enhancements is considered a derivative 
> work of the product. Software that merely uses or aggregates (i.e. links to) an otherwise 
> unmodified version of existing software is not considered a derivative work, and therefore
> it does not need to be released as under the same license, or even released as open source.
