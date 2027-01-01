# Optional Docker development

Status: **Planned**. Native source-built ROS 2 is the verified environment for this lab. No Dockerfile, Compose setup or Dev Container has been implemented or tested here.

Docker images package tools and user-space dependencies. Containers run processes from images; they still share the host kernel. Compose describes a set of containers, mounts and networks. A Dev Container adds an editor-oriented development environment definition. These are optional course concepts, not prerequisites for the current examples.

For ROS, plan DDS networking, shared memory, device access, GUI forwarding and file ownership before assuming a container behaves like a native shell. Avoid copying host credentials into an image. Pin a deliberate Jazzy/Noble base when implementing a future setup and record how its Python and dependency versions differ from the local Ubuntu 26.04 source build.

Exercise: create a disposable build-only container in a future change, build the same two packages and record the actual results. No container build or run command is claimed to work yet. See [official Docker ROS image information](https://hub.docker.com/_/ros).
