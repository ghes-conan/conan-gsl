#!/usr/bin/env bash

set -e
set -u

image=${ZBUILD_IMAGE:-gcr.io/dmz-vaticlabs-com/jenkins/conan-builder:7-latest}

zbuild="zbuild --image ${image}"

user="vatic"
channel="testing"

package="ms-gsl/3.0.0@${user}/${channel}"

echo "Going to build and upload ${package}"

profile=$1
build_type=$2

${zbuild} "conan user -c"
${zbuild} "conan user -r=conan-vatic -p vatic devtools"
${zbuild} "rm -rf ~/.conan/data/zen"
${zbuild} "conan create . ${user}/${channel} --profile=${profile} -s build_type=${build_type} --build missing --build ${package}"
${zbuild} "conan search ${package}"
${zbuild} "conan upload --force -r=conan-vatic --all ${package}"
