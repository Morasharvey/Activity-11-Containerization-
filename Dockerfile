# Start from a base Ubuntu image
FROM ubuntu:20.04

# Set environment variables to prevent interactive prompts
ENV DEBIAN_FRONTEND=noninteractive

# Update package lists and install Nginx and MySQL server
RUN apt-get update && \
    apt-get install -y nginx mysql-server && \
    apt-get clean

# Expose ports for Nginx (80) and MySQL (3306)
EXPOSE 80 3306

# Start Nginx and MySQL services, then keep the container running
CMD service nginx start && service mysql start && tail -f /dev/null
