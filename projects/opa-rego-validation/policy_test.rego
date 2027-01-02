package storage_review_test

import rego.v1
import data.storage_review.allow

valid := {"environment": "production", "resource_type": "object-storage", "encrypted": true, "owner": "example-team"}

test_valid if {
    allow with input as valid
}

test_encryption_false if {
    not allow with input as object.union(valid, {"encrypted": false})
}

test_encryption_missing if {
    not allow with input as object.remove(valid, ["encrypted"])
}

test_encryption_wrong_type if {
    not allow with input as object.union(valid, {"encrypted": "true"})
}

test_owner_blank if {
    not allow with input as object.union(valid, {"owner": "  "})
}

test_owner_wrong_type if {
    not allow with input as object.union(valid, {"owner": 123})
}

test_nonproduction if {
    not allow with input as object.union(valid, {"environment": "development"})
}

test_other_resource if {
    not allow with input as object.union(valid, {"resource_type": "compute"})
}
