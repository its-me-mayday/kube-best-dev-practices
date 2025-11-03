#!/bin/bash

docker build -t readiness-demo:local .
kind load docker-image readiness-demo:local --name kube-best-dev-practices