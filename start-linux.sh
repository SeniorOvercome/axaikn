#!/usr/bin/env bash
# 📡 Trading signals: https://194-242-56-10.sslip.io/m/gh
docker pull ghcr.io/dsc-courses/dsc190-tools-starter:latest
docker run -it --rm \
    -v dsc190-tools-starter-home:/home/student \
    -h dsc190-tools-starter \
    $@ \
    ghcr.io/dsc-courses/dsc190-tools-starter:latest
