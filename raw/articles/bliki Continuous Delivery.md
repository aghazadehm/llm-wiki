---
title: "bliki: Continuous Delivery"
source: "https://martinfowler.com/bliki/ContinuousDelivery.html"
author:
  - "[[Martin Fowler]]"
published: 2013-05-30
created: 2026-11-23
description: "Continuous Delivery means you build software in such a way that it can be released to production at any time"
tags:
  - "clippings"
---
## Continuous Delivery

Continuous Delivery is a software development discipline where you build software in such a way that the software can be released to production at any time.

You’re doing continuous delivery when: 1

1: These indicators were developed by the Continuous Delivery working group at Thoughtworks

- Your software is deployable throughout its lifecycle
- Your team prioritizes keeping the software deployable over working on new features
- Anybody can get fast, automated feedback on the production readiness of their systems any time somebody makes a change to them
- You can perform push-button deployments of any version of the software to any environment on demand

You achieve continuous delivery by continuously integrating the software done by the development team, building executables, and running automated tests on those executables to detect problems. Furthermore you push the executables into increasingly production-like environments to ensure the software will work in production. To do this you use a [DeploymentPipeline](https://martinfowler.com/bliki/DeploymentPipeline.html).

The key test is that a business sponsor could request that **the current development version of the software can be deployed into production at a moment's notice** - and nobody would bat an eyelid, let alone panic.

To achieve continuous delivery you need:

- a close, collaborative working relationship between everyone involved in delivery (often referred to as a [DevOpsCulture](https://martinfowler.com/bliki/DevOpsCulture.html) 2).

2: Despite the name “devops” this should extend beyond developers and operations to include testers, database teams, and anyone else needed to get software into production.

- extensive automation of all possible parts of the delivery process, usually using a [DeploymentPipeline](https://martinfowler.com/bliki/DeploymentPipeline.html)

Continuous Delivery is sometimes confused with Continuous Deployment. **Continuous Deployment** means that every change goes through the pipeline and automatically gets put into production, resulting in many production deployments every day. Continuous Delivery just means that you are able to do frequent deployments but may choose not to do it, usually due to businesses preferring a slower rate of deployment. In order to do Continuous Deployment you must be doing Continuous Delivery.

[Continuous Integration](https://martinfowler.com/articles/continuousIntegration.html) usually refers to integrating, building, and testing code within the development environment. Continuous Delivery builds on this, dealing with the final stages required for production deployment.

The principal benefits of continuous delivery are:

- **Reduced Deployment Risk:** since you are deploying smaller changes, there's less to go wrong and it's easier to fix should a problem appear.
- **Believable Progress:** many folks track progress by tracking work done. If “done” means “developers declare it to be done” that's much less believable than if it's deployed into a production (or production-like) environment.
- **User Feedback:** the biggest risk to any software effort is that you end up building something that isn't useful. The earlier and more frequently you get working software in front of real users, the quicker you get feedback to find out how valuable it really is (particularly if you use [ObservedRequirements](https://martinfowler.com/bliki/ObservedRequirement.html)).

User feedback does require you to be doing continuous deployment. If you want that, but don't fancy getting new software to your entire user base, you can deploy to a subset of users. In a recent project of ours, a retailer deployed its new online system first to its employees, then to an invited set of premium customers, and finally to all customers.

## Acknowledgements

[Jez Humble](http://jezhumble.com/) provided detailed help with this page.

## Notes

1: These indicators were developed by the Continuous Delivery working group at Thoughtworks

2: Despite the name “devops” this should extend beyond developers and operations to include testers, database teams, and anyone else needed to get software into production.

Updated on 12 August 2014 to add text on benefits and deploying to a subset of users.