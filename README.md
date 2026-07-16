# my_first_pkg — ROS 2 Service Example: Robot Finger Control

A simple ROS 2 (Python/rclpy) project demonstrating **client-server communication using custom services**. A client node sends an integer over a service call, and a server node interprets that number to simulate moving a specific robotic finger.

## 🧠 Concept

This project uses the **ROS 2 Service** communication pattern (request/response), as opposed to topics (pub/sub). It's a request-response model:

1. A **client** node sends a number (1–5) to a service.
2. A **server** node receives the number, logs it, and matches it to a corresponding action (e.g., "Thumb has moved").
3. The server sends back a `success` response to confirm the request was handled.

This is a good example project for learning:
- Custom `.srv` interface definitions
- `rclpy` service clients and servers
- Passing command-line arguments into a ROS 2 node
- Python's `match/case` statement for control flow

## 📦 Packages

| Package | Purpose |
|---|---|
| `my_first_pkg_interfaces` | Defines the custom `SendNumber.srv` interface |
| `my_first_pkg` | Contains the client (`robot`) and server (`robot_move_server`) nodes |

## 🔧 Service Definition

`SendNumber.srv`:
<img width="1366" height="685" alt="Screenshot (326)" src="https://github.com/user-attachments/assets/551ba313-5fda-4f2e-8f2d-61b952c8c579" />

