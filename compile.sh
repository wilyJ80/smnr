#!/bin/bash

set -ouxe pipefail

pandoc steiner.md -t beamer -o steiner.pdf --extract-media=./media
