from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="EmailHashesResponse200OutputResultsItemType0Hashes")


@_attrs_define
class EmailHashesResponse200OutputResultsItemType0Hashes:
    """
    Attributes:
        sha256 (str): Hex SHA-256 digest of the lowercased, trimmed address — 64 characters. The form most ad platforms
            expect, and the form Fiber's own hashed-email lookup matches on. Use this when your destination is not one of
            the named platforms.
        sha1 (str): Hex SHA-1 digest of the lowercased, trimmed address — 40 characters. A legacy format some platforms
            and older data warehouses still accept.
        md5 (str): Hex MD5 digest of the lowercased, trimmed address — 32 characters. A legacy format some platforms
            still accept.
        google_ads (str): Hex SHA-256, 64 characters. Google Ads is Google's search, display and video advertising
            platform, matching uploads through Customer Match and enhanced conversions. Unlike the platforms below it,
            Google cleans Gmail aliases first: dots and any `+suffix` are removed from the local part on gmail.com and
            googlemail.com, so this differs from `sha256` for those addresses.
        microsoft_ads (str): Hex SHA-256, 64 characters. Microsoft Advertising is Microsoft's search and native
            advertising platform, matching uploads through Customer Match and enhanced conversions. It cleans more
            aggressively than Google: accents are folded away and dots and any `+suffix` are removed from the local part on
            EVERY domain, not only Gmail's, so this differs from `sha256` for far more addresses than `googleAds` does.
        reddit_ads (str): Hex SHA-256, 64 characters. Reddit Ads is Reddit's advertising platform, matching uploads
            through advanced matching and its conversions API. It shares Microsoft Advertising's cleaning: accents are
            folded away and dots and any `+suffix` are removed from the local part on every domain, so this always equals
            `microsoftAds` and differs from `sha256` for far more addresses than `googleAds` does.
        uid2 (str): Base64 SHA-256, 44 characters including padding. UID2 (Unified ID 2.0) is The Trade Desk's open-
            source identity standard for the open web — a hashed-email-derived identifier intended to stand in for third-
            party cookies in programmatic buying. It is Base64 rather than hex, and cleans Gmail aliases like Google does
            but for gmail.com only, so googlemail.com addresses are hashed as-is.
        id5 (str): URL-safe Base64 of the ID5 partner-data string `1=<hash>`, where `<hash>` is the SHA-256 of the
            address with dots and any `+suffix` removed from the local part on every domain — 88 characters, no padding. ID5
            is an independent identity-resolution provider that stitches first-party identifiers together across the open
            web, used in header bidding and server-side identity resolution rather than being an ad network itself. The
            cleaning matches `microsoftAds` except that ID5 does not fold accents, so this equals the `microsoftAds` digest
            for a plain address and differs from it for an accented one. The payload carries the email identifier (partner
            id 1) only and is already encoded; if you need to combine it with other partner identifiers, build the partner-
            data string yourself from the same cleaned address.
        meta_ads (str): Hex SHA-256, 64 characters. Meta Ads is the advertising platform behind Facebook and Instagram,
            matching uploads through Custom Audiences and the Conversions API. It only lowercases and trims the address
            before hashing, so this always equals `sha256`.
        linkedin_ads (str): Hex SHA-256, 64 characters. LinkedIn Ads is LinkedIn's advertising platform, matching
            uploads through Matched Audiences and used mainly for B2B targeting. It only lowercases and trims the address
            before hashing, so this always equals `sha256`.
        snap_ads (str): Hex SHA-256, 64 characters. Snap Ads is Snapchat's advertising platform, matching uploads
            through its audience-matching tools. It only lowercases and trims the address before hashing, so this always
            equals `sha256`.
        tiktok_ads (str): Hex SHA-256, 64 characters. TikTok Ads is TikTok's advertising platform, matching uploads
            through its audience and events APIs. It only lowercases and trims the address before hashing, so this always
            equals `sha256`.
        x_ads (str): Hex SHA-256, 64 characters. X Ads is X's advertising platform (formerly Twitter Ads), matching
            uploads through its tailored-audience tools. It only lowercases and trims the address before hashing, so this
            always equals `sha256`.
        amazon_ads (str): Hex SHA-256, 64 characters. Amazon Ads is Amazon's advertising platform, covering sponsored
            products, display inventory and its demand-side platform. It only lowercases and trims the address before
            hashing, so this always equals `sha256`.
        pinterest_ads (str): Hex SHA-256, 64 characters. Pinterest Ads is Pinterest's advertising platform, matching
            uploads through its customer-list audiences. It only lowercases and trims the address before hashing, so this
            always equals `sha256`.
        yahoo_ads (str): Hex SHA-256, 64 characters. Yahoo Ads is Yahoo's advertising platform, which matches audiences
            on Yahoo ConnectID — a hashed-email-derived identifier — rather than on the address itself. It only lowercases
            and trims the address before hashing, so this always equals `sha256`.
        criteo_ads (str): Hex SHA-256, 64 characters. Criteo is a commerce-media and retargeting advertising platform;
            its current integrations take the standard digest rather than its older nested format. It only lowercases and
            trims the address before hashing, so this always equals `sha256`.
        live_ramp (str): Hex SHA-256, 64 characters. LiveRamp is a data onboarding and identity service rather than a
            single ad network: it turns first-party identifiers into its RampID and delivers the audience onward to many
            destinations. It only lowercases and trims the address before hashing, so this always equals `sha256`.
    """

    sha256: str
    sha1: str
    md5: str
    google_ads: str
    microsoft_ads: str
    reddit_ads: str
    uid2: str
    id5: str
    meta_ads: str
    linkedin_ads: str
    snap_ads: str
    tiktok_ads: str
    x_ads: str
    amazon_ads: str
    pinterest_ads: str
    yahoo_ads: str
    criteo_ads: str
    live_ramp: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        sha256 = self.sha256

        sha1 = self.sha1

        md5 = self.md5

        google_ads = self.google_ads

        microsoft_ads = self.microsoft_ads

        reddit_ads = self.reddit_ads

        uid2 = self.uid2

        id5 = self.id5

        meta_ads = self.meta_ads

        linkedin_ads = self.linkedin_ads

        snap_ads = self.snap_ads

        tiktok_ads = self.tiktok_ads

        x_ads = self.x_ads

        amazon_ads = self.amazon_ads

        pinterest_ads = self.pinterest_ads

        yahoo_ads = self.yahoo_ads

        criteo_ads = self.criteo_ads

        live_ramp = self.live_ramp

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "sha256": sha256,
                "sha1": sha1,
                "md5": md5,
                "googleAds": google_ads,
                "microsoftAds": microsoft_ads,
                "redditAds": reddit_ads,
                "uid2": uid2,
                "id5": id5,
                "metaAds": meta_ads,
                "linkedinAds": linkedin_ads,
                "snapAds": snap_ads,
                "tiktokAds": tiktok_ads,
                "xAds": x_ads,
                "amazonAds": amazon_ads,
                "pinterestAds": pinterest_ads,
                "yahooAds": yahoo_ads,
                "criteoAds": criteo_ads,
                "liveRamp": live_ramp,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        sha256 = d.pop("sha256")

        sha1 = d.pop("sha1")

        md5 = d.pop("md5")

        google_ads = d.pop("googleAds")

        microsoft_ads = d.pop("microsoftAds")

        reddit_ads = d.pop("redditAds")

        uid2 = d.pop("uid2")

        id5 = d.pop("id5")

        meta_ads = d.pop("metaAds")

        linkedin_ads = d.pop("linkedinAds")

        snap_ads = d.pop("snapAds")

        tiktok_ads = d.pop("tiktokAds")

        x_ads = d.pop("xAds")

        amazon_ads = d.pop("amazonAds")

        pinterest_ads = d.pop("pinterestAds")

        yahoo_ads = d.pop("yahooAds")

        criteo_ads = d.pop("criteoAds")

        live_ramp = d.pop("liveRamp")

        email_hashes_response_200_output_results_item_type_0_hashes = cls(
            sha256=sha256,
            sha1=sha1,
            md5=md5,
            google_ads=google_ads,
            microsoft_ads=microsoft_ads,
            reddit_ads=reddit_ads,
            uid2=uid2,
            id5=id5,
            meta_ads=meta_ads,
            linkedin_ads=linkedin_ads,
            snap_ads=snap_ads,
            tiktok_ads=tiktok_ads,
            x_ads=x_ads,
            amazon_ads=amazon_ads,
            pinterest_ads=pinterest_ads,
            yahoo_ads=yahoo_ads,
            criteo_ads=criteo_ads,
            live_ramp=live_ramp,
        )

        email_hashes_response_200_output_results_item_type_0_hashes.additional_properties = d
        return email_hashes_response_200_output_results_item_type_0_hashes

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
