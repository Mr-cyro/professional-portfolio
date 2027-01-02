package storage_review

import rego.v1

default allow := false

allow if {
    input.environment == "production"
    input.resource_type == "object-storage"
    input.encrypted == true
    is_string(input.owner)
    trim_space(input.owner) != ""
}
