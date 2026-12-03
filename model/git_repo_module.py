from dataclasses import dataclass
from typing import List, Optional

@dataclass
class Owner:
    login: str
    id: int
    node_id: str
    avatar_url: str
    url: str
    html_url: str
    followers_url: str
    following_url: str
    gists_url: str
    starred_url: str
    subscriptions_url: str
    organizations_url: str
    repos_url: str
    events_url: str
    received_events_url: str
    type: str
    site_admin: bool
    name: Optional[str] = None
    email: Optional[str] = None
    gravatar_id: Optional[str] = None
    starred_at: Optional[str] = None
    user_view_type: Optional[str] = None

@dataclass
class RepoModel:
    id: int
    name: str
    full_name: str
    private: bool
    full_name: str
    node_id: str
    owner: Owner
    # token:int
    description: Optional[str]=None
