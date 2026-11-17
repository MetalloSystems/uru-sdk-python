from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.identity_provider_config_request_security import IdentityProviderConfigRequestSecurity
from ..types import UNSET, Unset

T = TypeVar("T", bound="IdentityProviderConfigRequest")


@_attrs_define
class IdentityProviderConfigRequest:
    """Holds the settings that depend on the provider type: issuer and groups_claim, tenant, hosted_domain or the directory
    settings.

        Attributes:
            bind_dn (str | Unset): The account Uru searches the directory as. Empty, with no bind password, searches
                anonymously.
            ca_cert (str | Unset): The PEM certificate of the authority that issued the directory's certificate. Empty means
                the system's trusted authorities. Not with plain.
            email_attr (str | Unset): The attribute holding a user's email. Empty means mail for ldap and userPrincipalName
                for active_directory.
            group_base_dn (str | Unset): Where groups are searched. Empty means no groups are read.
            group_filter (str | Unset): Narrows which entries are groups. Empty means the directory type's usual filter.
            group_member_attr (str | Unset): The group attribute that lists its members' DNs. Empty means member, and for
                active_directory its form that includes nested groups.
            groups_claim (str | Unset): The ID token claim holding the user's groups. Optional, for okta, keycloak and
                generic_oidc. Each value must name exactly one group at the provider, such as a group ID or a unique full path,
                never a name two groups can share. Empty means no groups are read.
            host (str | Unset): The directory server as host:port. Required for ldap and active_directory.
            hosted_domain (str | Unset): Limits sign-in to one Google Workspace domain. Optional, for google_workspace.
            insecure_skip_verify (bool | Unset): Accepts any server certificate without checking it. Only with ldaps or
                starttls, and only for test labs.
            issuer (str | Unset): The OIDC issuer URL. Required for okta, keycloak and generic_oidc.
            security (IdentityProviderConfigRequestSecurity | Unset): How the connection to the directory is secured: ldaps,
                starttls or plain. Required for ldap and active_directory. Plain sends passwords unencrypted.
            tenant (str | Unset): The Microsoft tenant id. Required for entra_id.
            user_base_dn (str | Unset): Where user accounts are searched. Required for ldap and active_directory.
            user_filter (str | Unset): Narrows which entries are user accounts. Empty means the directory type's usual
                filter.
            username_attr (str | Unset): The attribute users sign in with. Empty means uid for ldap and sAMAccountName for
                active_directory.
    """

    bind_dn: str | Unset = UNSET
    ca_cert: str | Unset = UNSET
    email_attr: str | Unset = UNSET
    group_base_dn: str | Unset = UNSET
    group_filter: str | Unset = UNSET
    group_member_attr: str | Unset = UNSET
    groups_claim: str | Unset = UNSET
    host: str | Unset = UNSET
    hosted_domain: str | Unset = UNSET
    insecure_skip_verify: bool | Unset = UNSET
    issuer: str | Unset = UNSET
    security: IdentityProviderConfigRequestSecurity | Unset = UNSET
    tenant: str | Unset = UNSET
    user_base_dn: str | Unset = UNSET
    user_filter: str | Unset = UNSET
    username_attr: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        bind_dn = self.bind_dn

        ca_cert = self.ca_cert

        email_attr = self.email_attr

        group_base_dn = self.group_base_dn

        group_filter = self.group_filter

        group_member_attr = self.group_member_attr

        groups_claim = self.groups_claim

        host = self.host

        hosted_domain = self.hosted_domain

        insecure_skip_verify = self.insecure_skip_verify

        issuer = self.issuer

        security: str | Unset = UNSET
        if not isinstance(self.security, Unset):
            security = self.security.value

        tenant = self.tenant

        user_base_dn = self.user_base_dn

        user_filter = self.user_filter

        username_attr = self.username_attr

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if bind_dn is not UNSET:
            field_dict["bind_dn"] = bind_dn
        if ca_cert is not UNSET:
            field_dict["ca_cert"] = ca_cert
        if email_attr is not UNSET:
            field_dict["email_attr"] = email_attr
        if group_base_dn is not UNSET:
            field_dict["group_base_dn"] = group_base_dn
        if group_filter is not UNSET:
            field_dict["group_filter"] = group_filter
        if group_member_attr is not UNSET:
            field_dict["group_member_attr"] = group_member_attr
        if groups_claim is not UNSET:
            field_dict["groups_claim"] = groups_claim
        if host is not UNSET:
            field_dict["host"] = host
        if hosted_domain is not UNSET:
            field_dict["hosted_domain"] = hosted_domain
        if insecure_skip_verify is not UNSET:
            field_dict["insecure_skip_verify"] = insecure_skip_verify
        if issuer is not UNSET:
            field_dict["issuer"] = issuer
        if security is not UNSET:
            field_dict["security"] = security
        if tenant is not UNSET:
            field_dict["tenant"] = tenant
        if user_base_dn is not UNSET:
            field_dict["user_base_dn"] = user_base_dn
        if user_filter is not UNSET:
            field_dict["user_filter"] = user_filter
        if username_attr is not UNSET:
            field_dict["username_attr"] = username_attr

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        bind_dn = d.pop("bind_dn", UNSET)

        ca_cert = d.pop("ca_cert", UNSET)

        email_attr = d.pop("email_attr", UNSET)

        group_base_dn = d.pop("group_base_dn", UNSET)

        group_filter = d.pop("group_filter", UNSET)

        group_member_attr = d.pop("group_member_attr", UNSET)

        groups_claim = d.pop("groups_claim", UNSET)

        host = d.pop("host", UNSET)

        hosted_domain = d.pop("hosted_domain", UNSET)

        insecure_skip_verify = d.pop("insecure_skip_verify", UNSET)

        issuer = d.pop("issuer", UNSET)

        _security = d.pop("security", UNSET)
        security: IdentityProviderConfigRequestSecurity | Unset
        if isinstance(_security, Unset):
            security = UNSET
        else:
            security = IdentityProviderConfigRequestSecurity(_security)

        tenant = d.pop("tenant", UNSET)

        user_base_dn = d.pop("user_base_dn", UNSET)

        user_filter = d.pop("user_filter", UNSET)

        username_attr = d.pop("username_attr", UNSET)

        identity_provider_config_request = cls(
            bind_dn=bind_dn,
            ca_cert=ca_cert,
            email_attr=email_attr,
            group_base_dn=group_base_dn,
            group_filter=group_filter,
            group_member_attr=group_member_attr,
            groups_claim=groups_claim,
            host=host,
            hosted_domain=hosted_domain,
            insecure_skip_verify=insecure_skip_verify,
            issuer=issuer,
            security=security,
            tenant=tenant,
            user_base_dn=user_base_dn,
            user_filter=user_filter,
            username_attr=username_attr,
        )

        identity_provider_config_request.additional_properties = d
        return identity_provider_config_request

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
