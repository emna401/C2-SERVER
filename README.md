# C2 Server – Client–Server Command and Monitoring Platform

**Python-Based Client–Server Architecture for Agent Management, Monitoring, and Security Analysis**

![Python](https://img.shields.io/badge/Python-3.x-blue)
![SQLite](https://img.shields.io/badge/Database-SQLite-lightgrey)
![Platform](https://img.shields.io/badge/Platform-Kali%20Linux-purple)
![Project](https://img.shields.io/badge/Type-Academic%20Project-green)

## 1. Overview

**C2 Server** is a Python-based experimental client–server application designed to study centralized agent management, connection monitoring, communication mechanisms, and remote administration concepts in a controlled laboratory environment.

The project implements a central server responsible for receiving agent connections, identifying connected agents, tracking their activity, and managing communication sessions.

It combines several components:

- A central Python server.
- Client agents that establish connections with the server.
- An interactive command-line console.
- A Web-based monitoring interface.
- A REST API for accessing server information.
- An SQLite database for data persistence.
- Logging mechanisms for activity tracking.
- An automatic reconnection mechanism.

The project provides an opportunity to explore client–server communication, network services, API development, database management, and security risks associated with remote administration architectures.

**Project status:** Academic prototype developed for educational and experimental purposes. The implementation and security of its components require further validation before any production use.

## 2. Objectives

The main objectives of the project are:

- Understand client–server architecture and TCP communication.
- Implement a centralized server for managing agent connections.
- Identify and monitor connected agents.
- Explore communication and session management mechanisms.
- Provide a command-line interface for laboratory administration.
- Develop a Web interface for centralized monitoring.
- Expose server information through a REST API.
- Store agent, command, and session information using SQLite.
- Implement logging and activity tracking.
- Study automatic reconnection mechanisms.
- Identify security risks associated with remote administration systems.
- Apply security principles to a controlled laboratory environment.

## 3. Main Features

### 3.1 Central Server

The central server manages communication with connected agents.

Its main responsibilities include:

- Listening for incoming TCP connections.
- Managing agent connection requests.
- Assigning and tracking agent identifiers.
- Maintaining connection status.
- Monitoring agent activity.
- Managing communication sessions.
- Recording relevant events.

The documented communication service uses TCP port `4443`.

### 3.2 Agent Management

The application provides mechanisms for organizing and monitoring connected agents.

The information associated with each agent includes:

- Agent identifier.
- IP address.
- Source port.
- Connection timestamp.
- Last activity timestamp.
- Connection status.
- System information.

The server maintains an overview of the agents registered in the laboratory environment.

### 3.3 Interactive Command-Line Interface

The project includes an interactive console for managing laboratory sessions and accessing available diagnostic information.

The interface supports:

- Listing registered agents.
- Selecting an agent.
- Displaying session information.
- Consulting diagnostic information.
- Viewing command execution results.
- Monitoring communication activity.

Diagnostic operations may concern the operating system, current user, working directory, network configuration, and running processes.

### 3.4 Web Monitoring Dashboard

The Web interface provides a centralized view of the server and its connected agents.

The dashboard includes:

- An indicator of the number of active agents.
- Agent information cards.
- Connection and activity information.
- A terminal-style area for displaying exchanges and results.
- A command input area.
- Quick access to available diagnostic functions.

The documented Web interface uses port `5000`.

### 3.5 REST API

The application exposes a REST API to access server information and interact with supported application resources.

The API provides endpoints for operations such as:

- Retrieving the list of agents.
- Consulting agent information.
- Accessing server statistics.
- Retrieving command records.
- Generating or downloading reports.

The API uses JSON-formatted responses to exchange structured information.

**Security consideration:** Endpoints capable of transmitting commands or modifying remote state are sensitive. They must remain disabled or strictly restricted in the academic prototype.

### 3.6 SQLite Database Management

The project uses SQLite to provide persistent storage.

The database file is:

`c2_database.db`

The documented database structure includes four main tables:

| Table | Purpose |
|---|---|
| `agents` | Stores information about registered agents. |
| `commands` | Stores command records, results, dates, and statuses. |
| `files` | Organizes information associated with file records. |
| `sessions` | Stores communication session information. |

The database supports information retrieval, activity tracking, and examination of recorded laboratory operations.

### 3.7 Logging and Monitoring

Logging mechanisms provide traceability of relevant application events.

They support:

- Tracking server activity.
- Recording connection events.
- Monitoring agent activity.
- Reviewing communication sessions.
- Investigating application errors.
- Supporting laboratory troubleshooting.

### 3.8 Automatic Reconnection

The project includes an automatic reconnection mechanism intended to restore communication after a temporary connection interruption.

This functionality makes it possible to study connection recovery and the management of communication sessions.

## 4. Technologies Used

| Category | Technologies |
|---|---|
| Programming language | Python |
| Operating environment | Kali Linux |
| Communication | TCP/IP |
| Server communication port | 4443 |
| Web interface | Port 5000 |
| Web technology | Python Web framework |
| API | REST API, HTTP, JSON |
| Database | SQLite |
| Database file | `c2_database.db` |
| Interfaces | Command-Line Interface, Web Dashboard |
| Logging | Python logging mechanisms |
| Virtualization | VirtualBox |
| Testing environment | Localhost / Isolated virtual network |

*Note: The technologies and versions should be synchronized with the actual implementation and project dependencies.*

## 5. Project Architecture

The project follows a centralized client–server architecture.

The main components are:

1. **C2 Server:** Receives and manages agent connections.
2. **Agents:** Establish communication with the central server.
3. **CLI:** Provides an interactive management interface.
4. **Web Dashboard:** Displays agent and server information.
5. **REST API:** Exposes structured application resources.
6. **SQLite Database:** Stores persistent application information.
7. **Logging System:** Records relevant application events.

### Architecture Overview

```text
                  LABORATORY ENVIRONMENT
                           |
                           |
                 +-------------------+
                 |     C2 SERVER     |
                 |                   |
                 |  TCP Port: 4443   |
                 |  Web Port: 5000  |
                 +---------+---------+
                           |
          +----------------+----------------+
          |                |                |
          |                |                |
    +-----v------+   +-----v------+   +-----v------+
    |  Agent 01  |   |  Agent 02  |   |  Agent 03  |
    +------------+   +------------+   +------------+
                           |
                 +---------+---------+
                 |                   |
          +------v------+     +------v------+
          | CLI Console |     | Web Dashboard|
          +-------------+     +-------------+
                 |                   |
                 +---------+---------+
                           |
                    +------v------+
                    |  REST API   |
                    +------+------+
                           |
                    +------v------+
                    |   SQLite    |
                    |  Database  |
                    +-------------+
```

The diagram represents the logical organization of the application. The actual implementation may organize these components differently.

### Documented Network Configuration

| Component | Port | Purpose |
|---|---:|---|
| C2 Server | `4443/TCP` | Agent communication |
| Web Interface | `5000/TCP` | Web monitoring interface |

For local testing, the server can use the loopback address `127.0.0.1`.

## 6. Installation

### 6.1 Prerequisites

Before preparing the project environment, ensure that the following tools are available:

- Kali Linux or another compatible Linux distribution.
- Python 3.
- pip.
- Git.
- SQLite.
- A virtual environment.
- VirtualBox (optional, for isolated laboratory testing).

### 6.2 Clone the Repository

```bash
git clone https://github.com/USERNAME/C2-Server.git
cd C2-Server
```

Replace `USERNAME` with the GitHub account or organization hosting the repository.

### 6.3 Create a Virtual Environment

```bash
python3 -m venv venv
```

Activate the environment:

```bash
source venv/bin/activate
```

### 6.4 Install Dependencies

If the repository contains a `requirements.txt` file:

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 6.5 Verify SQLite Availability

Check the SQLite installation:

```bash
sqlite3 --version
```

Python can also be checked for SQLite support:

```bash
python3 -c "import sqlite3; print(sqlite3.sqlite_version)"
```

### 6.6 Configure the Laboratory Environment

Before launching the application:

- Verify the server configuration.
- Check the communication port.
- Confirm the Web interface configuration.
- Verify the database path.
- Ensure that the test environment is isolated.
- Use only authorized laboratory machines.

**Important:** The installation commands above describe a standard Python setup. Actual dependencies, configuration files, and startup commands must correspond to the repository implementation.

## 7. Running the Application

The application is intended to run in a controlled laboratory environment.

The documented services are:

| Service | Address | Port |
|---|---|---:|
| C2 Server | `127.0.0.1` | `4443` |
| Web Dashboard | `http://127.0.0.1:5000` | `5000` |

The actual launch commands depend on the entry points provided by the repository.

### 7.1 Command-Line Interface

The CLI provides access to the available management and diagnostic functions.

### 7.2 Web Dashboard

The Web dashboard provides a visual overview of connected agents and application activity.

Documented local address:

```text
http://127.0.0.1:5000
```

### 7.3 REST API

The REST API provides structured access to application information.

Its responses use JSON to represent agent information, statistics, and other available resources.

### 7.4 Database

The SQLite database stores application information in:

```text
c2_database.db
```

The database can be examined using SQLite-compatible tools.

*Note: Exact startup commands and API documentation URLs should be added after verification against the actual source code.*

## 8. Typical Laboratory Workflow

The project can be studied through the following stages.

### 8.1 Server Initialization

- Prepare the isolated laboratory environment.
- Verify the server configuration.
- Check the availability of the required services.
- Confirm the expected listening ports.

### 8.2 Agent Connection Monitoring

- Establish authorized laboratory connections.
- Observe the agent registration process.
- Identify registered agents.
- Examine connection timestamps and status information.

### 8.3 Interface Exploration

- Examine the CLI structure.
- Explore the Web dashboard.
- Consult the information displayed for each agent.
- Review available diagnostic information.

### 8.4 API Examination

- Inspect the available HTTP routes.
- Examine JSON response structures.
- Consult agent information.
- Review application statistics.
- Study report-generation capabilities.

### 8.5 Database Examination

- Identify the SQLite database file.
- List the available tables.
- Examine the `agents` and `commands` records.
- Review session information.
- Verify data persistence.

### 8.6 Logging and Reconnection Analysis

- Examine application logs.
- Identify connection and disconnection events.
- Observe the reconnection mechanism in a controlled test.
- Review the resulting changes in application records.

## 9. Testing and Verification

The project can be evaluated through functional and technical checks.

| Test Area | Verification Objective |
|---|---|
| Server availability | Confirm that the server starts correctly. |
| Port verification | Check ports `4443` and `5000`. |
| Agent management | Verify agent registration and status tracking. |
| CLI | Examine the interactive interface. |
| Web dashboard | Verify the display of agent information. |
| REST API | Inspect JSON responses and available resources. |
| SQLite | Verify database structure and persistence. |
| Logging | Examine recorded application events. |
| Reconnection | Observe recovery after a controlled interruption. |

The results should be documented using screenshots, terminal outputs, and application logs produced during actual laboratory execution.

No test result should be presented as validated unless it has been reproduced in the environment.

## 10. Security Considerations

C2 architectures provide centralized communication and remote administration capabilities. These capabilities can also introduce significant security risks when misconfigured or used without authorization.

The project is therefore restricted to an educational and controlled environment.

### 10.1 Laboratory Isolation

The recommended testing conditions include:

- Isolated virtual machines.
- Local or host-only networking.
- Authorized test agents.
- Fictitious laboratory data.
- Restricted network exposure.
- Controlled access to the server.

### 10.2 Access Control

Access to the server and its interfaces should be restricted.

Recommended security measures include:

- Restricting access to authorized users.
- Avoiding unnecessary network exposure.
- Protecting sensitive API endpoints.
- Validating incoming requests.
- Limiting access to diagnostic operations.

### 10.3 Communication Security

Communication channels should be examined for potential weaknesses.

Security improvements may include:

- Authentication of communicating components.
- Secure communication channels.
- Input validation.
- Session management.
- Protection against unauthorized connections.

### 10.4 Database Security

The SQLite database may contain sensitive operational information.

Recommended measures include:

- Restricting database file permissions.
- Protecting stored information.
- Avoiding the storage of real credentials.
- Validating database operations.
- Maintaining appropriate backups.

### 10.5 Sensitive Functionality

The project may expose capabilities associated with remote system control.

The academic demonstration excludes intrusive surveillance, credential collection, unauthorized persistence, security evasion, data exfiltration, and lateral movement.

Only authorized, non-intrusive diagnostic and monitoring operations should be considered.

**Warning:** This project is an academic prototype. It must not be deployed against systems or networks without explicit authorization.

## 11. Known Limitations

The project requires further validation and security improvement.

| Area | Considerations |
|---|---|
| Authentication | Access-control mechanisms require security validation. |
| Communication | Secure transport and agent authentication require evaluation. |
| API security | Sensitive routes require strict access restrictions. |
| Database | Stored information requires appropriate protection. |
| Logging | Log integrity and retention require further examination. |
| Reconnection | Recovery behavior should be tested under different conditions. |
| Multi-agent management | Concurrent connection handling requires validation. |
| Error handling | Failure and exception scenarios require additional testing. |
| Deployment | Network exposure and configuration require hardening. |

These limitations provide opportunities for future development and security assessment.

## 12. Future Improvements

Potential improvements include:

- Strengthen authentication and access control.
- Improve agent identity verification.
- Secure communication between components.
- Implement API authorization and request validation.
- Improve database protection.
- Strengthen logging and audit traceability.
- Add monitoring and performance indicators.
- Improve error handling and connection recovery.
- Expand functional and security testing.
- Introduce systematic security assessments.
- Improve technical documentation and deployment reproducibility.

## 13. Academic Context

This project explores several areas of computer science and cybersecurity:

- Client–server architecture.
- TCP/IP communication.
- Linux system administration.
- Python development.
- REST API design.
- Web application development.
- SQLite database management.
- Logging and monitoring.
- Network security.
- Security auditing and risk analysis.

It provides a practical environment for understanding centralized communication systems and examining the security implications of remote administration technologies.

## 14. License

No license has been specified yet.

Before publishing the repository, select an appropriate license and add a `LICENSE` file if the project is intended to be reused or distributed.

## 15. Author

**C2 Server – Client–Server Command and Monitoring Platform**

Academic project focused on Python development, client–server communication, agent monitoring, API integration, database management, and cybersecurity analysis.

**C2 Server**

Client–Server Architecture • Python • REST API • SQLite • Cybersecurity
