drop database if exists tourdibo;
create database tourdibo;
use tourdibo;

create table users (
  id int auto_increment,
  username varchar(50) unique not null,
  email varchar(100) unique not null,
  password_hash varchar(255) not null,
  name varchar(100) not null,
  phone varchar(20),
  photo longblob,
  bio text,
  dob date,
  blood_group enum('a+','a-','b+','b-','ab+','ab-','o+','o-'),
  role enum('admin', 'tourist', 'guide') not null,
  gender enum('male','female','other'),
  tshirt_size enum('xs','s','m','l','xl','xxl'),
  identification_no varchar(100),
  loyalty_points int default 0,
  created_at timestamp default current_timestamp,
  is_active boolean default false,
  constraint pk_users primary key (id)
);

create table tours (
  id int auto_increment,
  title varchar(150) not null,
  photo longblob,
  description text,
  location varchar(150),
  start_date date,
  end_date date,
  price decimal(10,2),
  points_earned int default 0,
  slot_limit int,
  tour_type enum('solo','couple','family','group','corporate') default 'solo',
  is_draft boolean default false,
  created_at timestamp default current_timestamp,
  constraint pk_tours primary key (id)
);

create table tour_images (
  id int auto_increment,
  tour_id int not null,
  photo longblob not null,
  uploaded_at timestamp default current_timestamp,
  constraint pk_tour_images primary key (id),
  constraint fk_tour_images_tours foreign key (tour_id) references tours(id) on delete cascade
);

create table wishlist (
  id int auto_increment,
  user_id int not null,
  tour_id int not null,
  saved_at timestamp default current_timestamp,
  unique (user_id, tour_id),
  constraint pk_wishlist primary key (id),
  constraint fk_wishlist_users foreign key (user_id) references users(id) on delete cascade,
  constraint fk_wishlist_tours foreign key (tour_id) references tours(id) on delete cascade
);

create table tour_guide_assignments (
  id int auto_increment,
  tour_id int not null unique,
  guide_id int not null,
  assigned_at timestamp default current_timestamp,
  assignment_status enum('confirmed', 'pending') default 'confirmed',
  constraint pk_tour_guide_assignments primary key (id),
  constraint fk_tour_guide_assignments_tours foreign key (tour_id) references tours(id) on delete cascade,
  constraint fk_tour_guide_assignments_users foreign key (guide_id) references users(id) on delete cascade
);

create table tags (
    id int auto_increment,
    name varchar(100) not null,
    constraint pk_tags primary key (id)
);

create table tour_tags (
    id int auto_increment,
    tour_id int not null,
    tag_id int not null,
    constraint pk_tour_tags primary key (id),
    constraint fk_tour_tags_tours foreign key (tour_id) references tours(id) on delete cascade,
    constraint fk_tour_tags_tags foreign key (tag_id) references tags(id) on delete cascade,
    unique(tour_id, tag_id)
);

create table tour_plans (
  id int auto_increment,
  tour_id int not null,
  day_no int,
  plan_title varchar(150),
  details text,
  start_time time,
  end_time time,
  status enum('pending','completed','cancelled') default 'pending',
  constraint pk_tour_plans primary key (id),
  constraint fk_tour_plans_tours foreign key (tour_id) references tours(id) on delete cascade
);

create table tour_members (
  id int auto_increment,
  tour_id int not null,
  user_id int not null,
  registered_on timestamp default current_timestamp,
  status enum('confirmed','refund_pending','refunded') default 'confirmed',
  kits_distributed boolean default false,
  constraint pk_tour_members primary key (id),
  constraint fk_tour_members_tours foreign key (tour_id) references tours(id) on delete cascade,
  constraint fk_tour_members_users foreign key (user_id) references users(id) on delete cascade,
  unique(tour_id, user_id)
);

create table guests (
  id int auto_increment,
  tour_id int not null,
  name varchar(100) not null,
  email varchar(100),
  phone varchar(20),
  added_by int not null,
  identification_no varchar(100),
  constraint pk_guests primary key (id),
  constraint fk_guests_tours foreign key (tour_id) references tours(id) on delete cascade,
  constraint fk_guests_users foreign key (added_by) references users(id) on delete cascade
);

create table tour_reviews (
  id int auto_increment,
  tour_id int not null,
  user_id int not null,
  rating int check (rating between 1 and 5),
  comment text,
  date timestamp default current_timestamp,
  constraint pk_tour_reviews primary key (id),
  constraint fk_tour_reviews_tours foreign key (tour_id) references tours(id) on delete cascade,
  constraint fk_tour_reviews_users foreign key (user_id) references users(id) on delete cascade,
  unique(tour_id, user_id)
);

create table direct_messages (
  id int auto_increment,
  sender_id int not null,
  receiver_id int not null,
  message text not null,
  timestamp timestamp default current_timestamp,
  constraint pk_direct_messages primary key (id),
  constraint fk_direct_messages_users_sender foreign key (sender_id) references users(id) on delete cascade,
  constraint fk_direct_messages_users_receiver foreign key (receiver_id) references users(id) on delete cascade
);

create table group_messages (
  id int auto_increment,
  sender_id int not null,
  tour_id int not null,
  message text not null,
  timestamp timestamp default current_timestamp,
  constraint pk_group_messages primary key (id),
  constraint fk_group_messages_users foreign key (sender_id) references users(id) on delete cascade,
  constraint fk_group_messages_tours foreign key (tour_id) references tours(id) on delete cascade
);

create table notifications (
  id int auto_increment,
  user_id int not null,
  title varchar(150),
  message text,
  read_status boolean default false,
  sent_by int,
  created_at timestamp default current_timestamp,
  constraint pk_notifications primary key (id),
  constraint fk_notifications_users_user foreign key (user_id) references users(id) on delete cascade,
  constraint fk_notifications_users_sentby foreign key (sent_by) references users(id) on delete cascade
);

create table emergencies (
  id int auto_increment,
  raised_by int not null,
  tour_id int not null,
  type enum('tourist','guide'),
  description text,
  status enum('open','resolved') default 'open',
  location varchar(150),
  created_at timestamp default current_timestamp,
  constraint pk_emergencies primary key (id),
  constraint fk_emergencies_users foreign key (raised_by) references users(id) on delete cascade,
  constraint fk_emergencies_tours foreign key (tour_id) references tours(id) on delete cascade
);

create table reports (
  id int auto_increment,
  reporter_id int not null,
  reported_id int not null,
  reason text,
  created_at timestamp default current_timestamp,
  constraint pk_reports primary key (id),
  constraint fk_reports_users_reporter foreign key (reporter_id) references users(id) on delete cascade,
  constraint fk_reports_users_reported foreign key (reported_id) references users(id) on delete cascade
);

create table offers (
  id int auto_increment,
  title varchar(150),
  description text,
  tour_id int not null,
  offer_amount decimal(5,2),
  points_required int,
  valid_till date,
  created_on timestamp default current_timestamp,
  constraint pk_offers primary key (id),
  constraint fk_offers_tours foreign key (tour_id) references tours(id) on delete cascade
);

create table offer_claims (
  id int auto_increment,
  user_id int not null,
  offer_id int not null,
  tour_id int not null,
  constraint pk_offer_claims primary key (id),
  constraint fk_offer_claims_users foreign key (user_id) references users(id) on delete cascade,
  constraint fk_offer_claims_offers foreign key (offer_id) references offers(id) on delete cascade,
  constraint fk_offer_claims_tours foreign key (tour_id) references tours(id) on delete cascade,
  unique(user_id, offer_id, tour_id)
);

create table discounts (
  id int auto_increment,
  discount_percent decimal(5,2),
  tour_id int not null,
  valid_till date,
  created_on timestamp default current_timestamp,
  constraint pk_discounts primary key (id),
  constraint fk_discounts_tours foreign key (tour_id) references tours(id) on delete cascade
);

create table payments (
  id int auto_increment,
  user_id int not null,
  tour_id int not null,
  method varchar(50),
  requested_on timestamp default current_timestamp,
  status enum('pending','completed','failed') default 'pending',
  constraint pk_payments primary key (id),
  constraint fk_payments_users foreign key (user_id) references users(id) on delete cascade,
  constraint fk_payments_tours foreign key (tour_id) references tours(id) on delete cascade
);

create table refunds (
  id int auto_increment,
  user_id int not null,
  tour_id int not null,
  reason text,
  approved_by int,
  status enum('requested','approved','rejected') default 'requested',
  constraint pk_refunds primary key (id),
  constraint fk_refunds_users_user foreign key (user_id) references users(id) on delete cascade,
  constraint fk_refunds_tours foreign key (tour_id) references tours(id) on delete cascade,
  constraint fk_refunds_users_approvedby foreign key (approved_by) references users(id) on delete cascade
);

create table guide_applications (
  id int auto_increment,
  user_id int not null,
  experience_years int not null,
  bio text,
  cv longblob,
  referred_by int,
  status enum('pending','approved','rejected') default 'pending',
  applied_at timestamp default current_timestamp,
  constraint pk_guide_applications primary key (id),
  constraint fk_guide_applications_users foreign key (user_id) references users(id) on delete cascade,
  constraint fk_guide_applications_guides foreign key (referred_by) references users(id) on delete cascade
);

create table guide_locations (
  id int auto_increment,
  guide_id int not null,
  latitude decimal(10,6),
  longitude decimal(10,6),
  updated_at timestamp default current_timestamp,
  constraint pk_guide_locations primary key (id),
  constraint fk_guide_locations_users foreign key (guide_id) references users(id) on delete cascade
);

create table guide_reviews (
    id int auto_increment,
    guide_id int not null,
    user_id int not null,
    tour_id int not null,
    rating int check (rating between 1 and 5),
    comment text,
    created_at datetime default current_timestamp,
    constraint pk_guide_reviews primary key (id),
    constraint fk_guide_reviews_guides foreign key (guide_id) references users(id) on delete cascade,
    constraint fk_guide_reviews_users foreign key (user_id) references users(id) on delete cascade,
    constraint fk_guide_reviews_tours foreign key (tour_id) references tours(id) on delete cascade
);

create table calendar_events (
  id int auto_increment,
  user_id int not null,
  title varchar(150),
  start_date date,
  end_date date,
  event_type enum('tour','busy','custom'),
  constraint pk_calendar_events primary key (id),
  constraint fk_calendar_events_users foreign key (user_id) references users(id) on delete cascade
);

create table support_requests (
  id int auto_increment,
  tourist_id int not null,
  tour_id int not null,
  request_type varchar(100),
  description text,	
  status enum('pending','resolved') default 'pending',
  created_at timestamp default current_timestamp,
  constraint pk_support_requests primary key (id),
  constraint fk_support_requests_users foreign key (tourist_id) references users(id),
  constraint fk_support_requests_tours foreign key (tour_id) references tours(id)
);

create table tokens (
  id int auto_increment,
  user_id int not null,
  token_id varchar(255) not null,
  generated_time timestamp default current_timestamp,
  expiry timestamp,
  is_used boolean default false,
  constraint pk_tokens primary key (id),
  constraint fk_tokens_users foreign key (user_id) references users(id)
);

create table req_money (
  id int auto_increment,
  requester_id int not null,
  receiver_id int not null,
  amount decimal(10,2),
  reason text,
  status enum('pending','approved','rejected') default 'pending',
  created_at timestamp default current_timestamp,
  constraint pk_req_money primary key (id),
  constraint fk_req_money_users_requester foreign key (requester_id) references users(id),
  constraint fk_req_money_users_receiver foreign key (receiver_id) references users(id)
);

create table custom_packages (
  id int auto_increment,
  user_id int not null,
  package_name varchar(150),
  description text,
  location varchar(150),
  start_date date,
  end_date date,
  status enum('pending','approved','rejected') default 'pending',
  created_at timestamp default current_timestamp,
  constraint pk_custom_packages primary key (id),
  constraint fk_custom_packages_users foreign key (user_id) references users(id)
);

create table tourist_emergency_contacts (
  id int auto_increment,
  tourist_id int not null,
  contact_name varchar(100),
  relationship varchar(50),
  phone varchar(20),
  constraint pk_tourist_emergency_contacts primary key (id),
  constraint fk_tourist_emergency_contacts_users foreign key (tourist_id) references users(id)
);

create table tour_attendance (
  id int auto_increment,
  tour_id int not null,
  user_id int not null,
  date date not null,
  status enum('present','absent'),
  recorded_at timestamp default current_timestamp,
  constraint pk_tour_attendance primary key (id),
  constraint fk_tour_attendance_tours foreign key (tour_id) references tours(id),
  constraint fk_tour_attendance_users foreign key (user_id) references users(id),
  unique(tour_id,user_id,date)
);

create table transactions (
    id int auto_increment,
    tour_id int null,
    added_by int not null,
    received_by int null,
    amount decimal(10,2) not null,
    description text,
    created_at timestamp default current_timestamp,
    constraint pk_transactions primary key (id),
    constraint fk_transactions_tours foreign key (tour_id) references tours(id) on delete cascade,
    constraint fk_transactions_users_addedby foreign key (added_by) references users(id) on delete cascade,
    constraint fk_transactions_users_receivedby foreign key (received_by) references users(id) on delete cascade
);
