# Telemetry Server Design Documentation

## Team Information
 * Team Members
   * Collin Bolles - cjb2849@rit.edu
   * Garnet Grimm  - gtg7470@rit.edu

## Introduction

### Purpose

The Telemetry Server aims to provide real time collection and storage of data collected
from the motorcycle. The goal of the project is to collect and push data from the
motorcycle to the webserver for data analysis.

### Glossary and Acronyms

|Term|Definition|
|------|---------|
| Bike Data | Any data that is collected from the motorcycle from the overseer |
| GUB | Gateway Utility Board |
| MVP | Minimum Viable Product |
| Overseer | Telemetry Server component running on Raspberry Pi on motorcycle |
| Web Server | Cloud based component of Telemetry Server |

## Requirements

The following include the basic requirements for the project as well as extra goals for
the project.

### Definition of MVP
The minimum viable product represent the basic requirements that are needed for the 
Telemetry Server to be successful and deployed in production. Failure to reach MVP will
result in the project not being used in production.

| Status | Title | Description |
|--------|-------|-------------|
| INCOMPLETE | SPI Data Collection | SPI interface to pull data from the GUB |
| INCOMPLETE | Overseer Data Pushing | Abstraction for sending bike data over MQTT |
| INCOMPLETE | Webserver Data Collection | Handlers on webserver to collect data sent over MQTT |
| INCOMPLETE | Data Storage | Storing data collected over MQTT into a database |
| INCOMPLETE | User Authentication | Handle user login/out into website |
| INCOMPLETE | Data Visualization | Visualization of collected data on the website |

### Enhancements
Enhancements are non-required functionality that may be a part of the Telemetry Server.
Enhancements are not required for the Telemetry Server to be used in production.

| Status | Title | Description |
|--------|-------|-------------|
| INCOMPLETE | Mobile Support | Data visualization and website support for mobile viewing|

## Application Domain

The Telemetry Server is physically constrained to two main sections. The Overseer
represents the component running on the motorcycle and the Webserver represents the cloud
computing component. The following diagram abstractly describes the separate aspects and 
how they interact with each other.

![Domain Model](resources/domain_model.png)

`Bike Data` is collected from the `GUB` by the `Overseer`. The `Bike Data` can represent
any data that is being collected from the motorcycle. The `Overseer` then sends the
`Bike Data` to the `Web Server`. The `Web Server` then stores the data into a
`Database`. The `Web Server` also has the ability to display the `Bike Data` on the 
`Website` which is accessible by the `User`.

## Architecture and Design

## Common

Contained in common is source which is shared between the Overseer and the Webserver.
Anything shared in terms of functionality or modeling is contained within the common
section.

