// Copy the step into a trusted TeamCity Kotlin DSL steps block.
script {
    name = "Offline RADEA manifest gate"
    scriptContent = "sh ci/linux/review.sh manifests/"
}
