-- Insert data into users (at least 10 records)
INSERT INTO users (username, email, password_hash, name, phone, bio, dob, blood_group, role, gender, tshirt_size, identification_no, loyalty_points, is_active) VALUES
('sparse_brainer', 'md.rakibulislamsabid179@gmail.com', 'a665a45920422f9d417e4867efdc4fb8a04a1f3fff1fa07e998e86f7f7a27ae3', 'System Admin', '01867428503', 'Main system administrator', '2003-10-31', 'b+', 'tourist', 'male', 's', 'ADMIN001', 0, true),
('john_doe', 'john@email.com', '$2y$10$hashedpassword', 'John Smith', '+8801711111112', 'Adventure enthusiast', '1990-05-20', 'a+', 'tourist', 'male', 'm', 'PASS123456', 250, true),
('sarah_m', 'sarah@email.com', '$2y$10$hashedpassword', 'Sarah Johnson', '+8801711111113', 'Nature lover and photographer', '1988-08-12', 'b+', 'tourist', 'female', 's', 'PASS123457', 180, true),
('guide_ahmed', 'ahmed@email.com', '$2y$10$hashedpassword', 'Ahmed Hassan', '+8801711111114', 'Professional guide with 8 years experience', '1985-11-30', 'ab+', 'guide', 'male', 'xl', 'GUIDE001', 500, true),
('emma_w', 'emma@email.com', '$2y$10$hashedpassword', 'Emma Wilson', '+8801711111115', 'Food and culture explorer', '1992-03-25', 'o-', 'tourist', 'female', 'm', 'PASS123458', 75, true),
('mike_c', 'mike@email.com', '$2y$10$hashedpassword', 'Mike Chen', '+8801711111116', 'Solo traveler', '1995-07-18', 'b-', 'tourist', 'male', 'l', 'PASS123459', 320, true),
('guide_maria', 'maria@email.com', '$2y$10$hashedpassword', 'Maria Garcia', '+8801711111117', 'Mountain expedition specialist', '1987-12-05', 'a-', 'guide', 'female', 'm', 'GUIDE002', 420, true),
('lisa_k', 'lisa@email.com', '$2y$10$hashedpassword', 'Lisa Kim', '+8801711111118', 'Family vacation planner', '1991-09-14', 'ab-', 'tourist', 'female', 'xs', 'PASS123460', 150, true),
('guide_raj', 'raj@email.com', '$2y$10$hashedpassword', 'Raj Patel', '+8801711111119', 'Historical sites expert', '1983-04-22', 'o+', 'guide', 'male', 'l', 'GUIDE003', 600, true),
('tom_b', 'tom@email.com', '$2y$10$hashedpassword', 'Tom Brown', '+8801711111120', 'Backpacker and blogger', '1993-06-30', 'a+', 'tourist', 'male', 'xl', 'PASS123461', 90, true),
('sophia_l', 'sophia@email.com', '$2y$10$hashedpassword', 'Sophia Lee', '+8801711111121', 'Luxury travel enthusiast', '1989-02-17', 'b+', 'tourist', 'female', 's', 'PASS123462', 280, true),
('guide_david', 'david@email.com', '$2y$10$hashedpassword', 'David Miller', '+8801711111122', 'Wildlife safari guide', '1986-10-08', 'ab+', 'guide', 'male', 'm', 'GUIDE004', 350, true);

-- Insert into guides (only for users with guide role)
INSERT INTO guides (id, availability_status, experience_years) VALUES
(4, 'available', 8),
(7, 'unavailable', 6),
(9, 'available', 10),
(12, 'available', 5);

-- Insert into tours (at least 10 records with logical dates and types)
INSERT INTO tours (title, description, location, start_date, end_date, price, points_earned, slot_limit, tour_type, is_draft) VALUES
('Sundarbans Adventure', 'Explore the majestic mangrove forest and wildlife', 'Sundarbans, Bangladesh', '2024-03-15', '2024-03-18', 12500.00, 250, 15, 'group', false),
('Cox''s Bazar Beach Retreat', 'Relax on the world''s longest natural sea beach', 'Cox''s Bazar, Bangladesh', '2024-04-01', '2024-04-03', 8500.00, 170, 20, 'couple', false),
('Sylhet Tea Garden Tour', 'Visit lush tea gardens and waterfalls', 'Sylhet, Bangladesh', '2024-03-25', '2024-03-27', 7200.00, 144, 12, 'family', false),
('Bandarban Trekking Expedition', 'Challenging trek through hill tracts', 'Bandarban, Bangladesh', '2024-04-10', '2024-04-13', 15000.00, 300, 8, 'solo', false),
('Historical Dhaka Walk', 'Explore old Dhaka''s rich history', 'Dhaka, Bangladesh', '2024-03-20', '2024-03-20', 2500.00, 50, 25, 'group', false),
('Saint Martin Island Getaway', 'Coral island paradise trip', 'Saint Martin Island, Bangladesh', '2024-05-01', '2024-05-04', 18000.00, 360, 10, 'couple', false),
('Rangamati Lake Tour', 'Serene boat tour through lakes and tribes', 'Rangamati, Bangladesh', '2024-04-15', '2024-04-17', 9500.00, 190, 15, 'family', false),
('Srimangal Wildlife Safari', 'Rainforest and wildlife exploration', 'Srimangal, Bangladesh', '2024-03-28', '2024-03-30', 11000.00, 220, 12, 'group', false),
('Corporate Team Building', 'Adventure activities for corporate teams', 'Gazipur, Bangladesh', '2024-04-05', '2024-04-06', 20000.00, 400, 30, 'corporate', false),
('Paharpur Buddhist Monastery', 'Ancient archaeological site visit', 'Naogaon, Bangladesh', '2024-04-08', '2024-04-09', 6000.00, 120, 18, 'solo', false),
('Upcoming Mountain Trek', 'Future trekking expedition', 'Bandarban, Bangladesh', '2024-06-01', '2024-06-05', 22000.00, 440, 6, 'group', true);

-- Insert into tour_images (multiple images for some tours)
INSERT INTO tour_images (tour_id, photo, uploaded_at) VALUES
(1, 'sundarbans_photo1', '2024-02-01 10:00:00'),
(1, 'sundarbans_photo2', '2024-02-01 10:05:00'),
(2, 'coxs_bazar_photo1', '2024-02-02 11:00:00'),
(3, 'sylhet_photo1', '2024-02-03 09:00:00'),
(4, 'bandarban_photo1', '2024-02-04 14:00:00'),
(5, 'dhaka_photo1', '2024-02-05 08:00:00'),
(6, 'saint_martin_photo1', '2024-02-06 16:00:00'),
(7, 'rangamati_photo1', '2024-02-07 10:30:00'),
(8, 'srimangal_photo1', '2024-02-08 12:00:00'),
(9, 'corporate_photo1', '2024-02-09 15:00:00');

-- Insert into wishlist (users saving tours they like)
INSERT INTO wishlist (user_id, tour_id, saved_at) VALUES
(2, 1, '2024-02-10 09:00:00'),
(2, 3, '2024-02-11 10:00:00'),
(3, 2, '2024-02-12 11:00:00'),
(3, 6, '2024-02-13 12:00:00'),
(5, 4, '2024-02-14 13:00:00'),
(5, 7, '2024-02-15 14:00:00'),
(6, 1, '2024-02-16 15:00:00'),
(8, 3, '2024-02-17 16:00:00'),
(10, 5, '2024-02-18 17:00:00'),
(11, 6, '2024-02-19 18:00:00');

-- Insert into tour_guide_assignments (assign guides to tours)
INSERT INTO tour_guide_assignments (tour_id, guide_id, assigned_at, assignment_status) VALUES
(1, 4, '2024-02-01 09:00:00', 'confirmed'),
(2, 7, '2024-02-02 10:00:00', 'confirmed'),
(3, 9, '2024-02-03 11:00:00', 'confirmed'),
(4, 12, '2024-02-04 12:00:00', 'confirmed'),
(5, 4, '2024-02-05 13:00:00', 'confirmed'),
(6, 7, '2024-02-06 14:00:00', 'confirmed'),
(7, 9, '2024-02-07 15:00:00', 'confirmed'),
(8, 12, '2024-02-08 16:00:00', 'confirmed'),
(9, 4, '2024-02-09 17:00:00', 'confirmed'),
(10, 7, '2024-02-10 18:00:00', 'confirmed');

-- Insert into tags
INSERT INTO tags (name) VALUES
('Adventure'),
('Beach'),
('Mountain'),
('Historical'),
('Cultural'),
('Wildlife'),
('Family'),
('Luxury'),
('Budget'),
('Hiking'),
('Photography'),
('Nature'),
('Relaxation'),
('Food'),
('Sightseeing');

-- Insert into tour_tags (assign multiple tags to tours)
INSERT INTO tour_tags (tour_id, tag_id) VALUES
(1, 1), (1, 6), (1, 12),
(2, 2), (2, 13), (2, 8),
(3, 7), (3, 12), (3, 5),
(4, 1), (4, 3), (4, 10),
(5, 4), (5, 5), (5, 15),
(6, 2), (6, 8), (6, 13),
(7, 7), (7, 12), (7, 5),
(8, 6), (8, 12), (8, 1),
(9, 1), (9, 7), (9, 15),
(10, 4), (10, 5), (10, 9);

-- Insert into tour_plans (detailed itinerary for tours)
INSERT INTO tour_plans (tour_id, day_no, plan_title, details, start_time, end_time, status) VALUES
(1, 1, 'Arrival and Orientation', 'Meet at starting point, safety briefing, boat preparation', '08:00:00', '10:00:00', 'pending'),
(1, 1, 'Mangrove Forest Exploration', 'Boat tour through mangrove forests, wildlife spotting', '10:30:00', '16:00:00', 'pending'),
(1, 2, 'Tiger Tracking', 'Early morning tiger tracking expedition', '06:00:00', '12:00:00', 'pending'),
(2, 1, 'Beach Arrival', 'Check-in at beach resort, lunch', '12:00:00', '14:00:00', 'pending'),
(2, 1, 'Sunset Beach Walk', 'Evening walk along the beach, photography', '17:00:00', '19:00:00', 'pending'),
(3, 1, 'Tea Garden Visit', 'Tour of largest tea garden, tea tasting session', '09:00:00', '13:00:00', 'pending'),
(4, 1, 'Trek Preparation', 'Gear check, route briefing, start trek', '07:00:00', '09:00:00', 'pending'),
(5, 1, 'Old Dhaka Heritage Walk', 'Visit Lalbagh Fort, Ahsan Manzil, Star Mosque', '08:00:00', '17:00:00', 'pending'),
(6, 1, 'Island Transfer', 'Boat transfer to Saint Martin Island', '08:00:00', '12:00:00', 'pending'),
(7, 1, 'Lake Boat Tour', 'Full day boat tour through Kaptai Lake', '09:00:00', '17:00:00', 'pending');

-- Insert into tour_members (users registered for tours with logical status)
INSERT INTO tour_members (tour_id, user_id, registered_on, status, kits_distributed) VALUES
-- Completed tours with kits distributed
(1, 2, '2024-02-05 10:00:00', 'confirmed', true),
(1, 3, '2024-02-05 11:00:00', 'confirmed', true),
(1, 5, '2024-02-06 09:00:00', 'confirmed', true),
-- Upcoming tours - kits not distributed yet
(2, 6, '2024-02-10 14:00:00', 'confirmed', false),
(2, 8, '2024-02-11 15:00:00', 'confirmed', false),
(3, 10, '2024-02-12 16:00:00', 'confirmed', false),
(3, 11, '2024-02-13 17:00:00', 'confirmed', false),
(4, 2, '2024-02-14 18:00:00', 'confirmed', false),
(5, 3, '2024-02-15 19:00:00', 'confirmed', false),
(6, 5, '2024-02-16 20:00:00', 'confirmed', false),
-- Refund cases
(7, 6, '2024-02-17 21:00:00', 'refunded', false),
(8, 8, '2024-02-18 22:00:00', 'refund_pending', false);

-- Insert into guests (people added by tour members)
INSERT INTO guests (tour_id, name, email, phone, added_by, identification_no) VALUES
(1, 'Jane Smith', 'jane@email.com', '+8801711111123', 2, 'GUEST001'),
(1, 'Robert Johnson', 'robert@email.com', '+8801711111124', 3, 'GUEST002'),
(2, 'Emily Davis', 'emily@email.com', '+8801711111125', 6, 'GUEST003'),
(3, 'Michael Wilson', 'michael@email.com', '+8801711111126', 10, 'GUEST004'),
(4, 'Sarah Brown', 'sarahb@email.com', '+8801711111127', 2, 'GUEST005'),
(5, 'David Lee', 'davidl@email.com', '+8801711111128', 3, 'GUEST006'),
(6, 'Jennifer Taylor', 'jennifer@email.com', '+8801711111129', 5, 'GUEST007'),
(7, 'Christopher Martin', 'chris@email.com', '+8801711111130', 6, 'GUEST008'),
(8, 'Amanda Clark', 'amanda@email.com', '+8801711111131', 8, 'GUEST009'),
(9, 'Daniel White', 'daniel@email.com', '+8801711111132', 2, 'GUEST010');

-- Insert into tour_reviews (reviews for completed tours)
INSERT INTO tour_reviews (tour_id, user_id, rating, comment, date) VALUES
(1, 2, 5, 'Amazing experience! Saw so much wildlife and the guide was fantastic.', '2024-03-19 10:00:00'),
(1, 3, 4, 'Great tour, but wish we had more time in certain areas.', '2024-03-19 11:00:00'),
(1, 5, 5, 'Once in a lifetime experience. Highly recommended!', '2024-03-20 09:00:00'),
(2, 6, 4, 'Beautiful beach and good accommodation.', '2024-04-04 14:00:00'),
(3, 10, 5, 'Tea gardens were breathtaking. Excellent organization.', '2024-03-28 16:00:00'),
(4, 2, 3, 'Challenging trek but worth it. Guide was very knowledgeable.', '2024-04-14 18:00:00'),
(5, 3, 4, 'Learned so much about Dhaka history. Well planned.', '2024-03-21 19:00:00'),
(6, 5, 5, 'Paradise on earth! Perfect getaway.', '2024-05-05 20:00:00'),
(7, 6, 2, 'Had to cancel due to emergency, refund process was slow.', '2024-04-16 21:00:00'),
(8, 8, 4, 'Good wildlife spotting and comfortable stay.', '2024-03-31 22:00:00');

-- Insert into direct_messages (private conversations)
INSERT INTO direct_messages (sender_id, receiver_id, message, timestamp) VALUES
(2, 4, 'Hi, I have a question about the Sundarbans tour equipment.', '2024-02-15 09:00:00'),
(4, 2, 'Sure, what would you like to know?', '2024-02-15 09:05:00'),
(3, 7, 'Is the Cox''s Bazar tour suitable for children?', '2024-02-16 10:00:00'),
(7, 3, 'Yes, it''s family-friendly with many activities for kids.', '2024-02-16 10:15:00'),
(5, 9, 'What''s the difficulty level of the Bandarban trek?', '2024-02-17 11:00:00'),
(9, 5, 'It''s moderate to difficult. Good physical fitness required.', '2024-02-17 11:20:00'),
(6, 12, 'Are cameras allowed on the wildlife safari?', '2024-02-18 14:00:00'),
(12, 6, 'Yes, photography is encouraged but no flash please.', '2024-02-18 14:10:00'),
(8, 4, 'Can I join the historical tour without prior booking?', '2024-02-19 15:00:00'),
(4, 8, 'We recommend booking in advance as slots fill quickly.', '2024-02-19 15:30:00');

-- Insert into group_messages (tour group chats)
INSERT INTO group_messages (sender_id, tour_id, message, timestamp) VALUES
(4, 1, 'Welcome everyone to Sundarbans tour group!', '2024-03-10 08:00:00'),
(2, 1, 'Excited for the adventure!', '2024-03-10 08:05:00'),
(3, 1, 'What time should we arrive?', '2024-03-10 08:10:00'),
(4, 1, 'Please arrive by 7:30 AM at the main gate.', '2024-03-10 08:15:00'),
(7, 2, 'Beach weather looks perfect for our tour!', '2024-03-25 09:00:00'),
(6, 2, 'Should we bring swimsuits?', '2024-03-25 09:05:00'),
(9, 3, 'Tea garden forecast shows sunny days ahead.', '2024-03-20 10:00:00'),
(10, 3, 'Perfect for photography!', '2024-03-20 10:15:00'),
(12, 4, 'Trekking gear checklist sent to everyone.', '2024-04-05 11:00:00'),
(2, 4, 'Received, thanks!', '2024-04-05 11:10:00');

-- Insert into notifications
INSERT INTO notifications (user_id, title, message, read_status, sent_by, created_at) VALUES
(2, 'Tour Confirmation', 'Your Sundarbans Adventure tour is confirmed', true, 1, '2024-02-05 10:00:00'),
(3, 'Tour Reminder', 'Sundarbans tour starts in 3 days', true, 1, '2024-03-12 09:00:00'),
(5, 'Payment Received', 'Your payment for Bandarban Trek has been processed', false, 1, '2024-02-14 11:00:00'),
(6, 'New Message', 'You have a new message from your guide', false, 4, '2024-02-18 14:00:00'),
(8, 'Tour Update', 'Cox''s Bazar tour schedule updated', true, 1, '2024-03-28 15:00:00'),
(10, 'Points Earned', 'You earned 144 loyalty points', false, 1, '2024-03-28 16:00:00'),
(11, 'Welcome Bonus', 'Welcome to Tourdibo! 50 points added', true, 1, '2024-02-01 17:00:00'),
(2, 'Refund Processed', 'Your refund for Rangamati tour has been approved', true, 1, '2024-04-18 18:00:00'),
(3, 'Review Reminder', 'How was your Historical Dhaka Walk?', false, 1, '2024-03-21 19:00:00'),
(5, 'Special Offer', '20% discount on your next mountain tour', false, 1, '2024-04-20 20:00:00');

-- Insert into emergencies
INSERT INTO emergencies (raised_by, tour_id, type, description, status, location, created_at) VALUES
(2, 1, 'tourist', 'Lost camera during boat tour', 'resolved', 'Sundarbans area', '2024-03-16 14:00:00'),
(3, 1, 'tourist', 'Minor allergic reaction to food', 'resolved', 'Tour camp', '2024-03-17 10:00:00'),
(6, 2, 'tourist', 'Lost passport in hotel', 'open', 'Cox''s Bazar resort', '2024-04-02 16:00:00'),
(5, 4, 'tourist', 'Sprained ankle during trek', 'resolved', 'Bandarban trail', '2024-04-11 11:00:00'),
(10, 3, 'tourist', 'Food poisoning symptoms', 'resolved', 'Sylhet hotel', '2024-03-26 20:00:00'),
(4, 1, 'guide', 'Boat engine trouble', 'resolved', 'Sundarbans river', '2024-03-17 08:00:00'),
(7, 2, 'guide', 'Unexpected weather conditions', 'open', 'Cox''s Bazar beach', '2024-04-02 07:00:00'),
(9, 3, 'guide', 'Transportation delay', 'resolved', 'Sylhet road', '2024-03-25 06:00:00'),
(12, 4, 'guide', 'Missing trekking equipment', 'resolved', 'Bandarban base', '2024-04-10 09:00:00'),
(2, 5, 'tourist', 'Wallet stolen in crowded area', 'open', 'Old Dhaka', '2024-03-20 15:00:00');

-- Insert into reports
INSERT INTO reports (reporter_id, reported_id, type, reason, created_at) VALUES
(2, 4, 'guide', 'Guide was frequently late and unprepared', '2024-03-19 10:00:00'),
(3, 6, 'tourist', 'Fellow tourist was disruptive during activities', '2024-04-04 11:00:00'),
(5, 12, 'guide', 'Safety protocols not followed during trek', '2024-04-14 12:00:00'),
(6, 8, 'tourist', 'Harassment during group activities', '2024-04-03 13:00:00'),
(8, 7, 'guide', 'Poor communication and organization', '2024-04-17 14:00:00'),
(10, 3, 'tourist', 'Theft suspicion from hotel room', '2024-03-29 15:00:00'),
(11, 9, 'guide', 'Inappropriate behavior towards female tourists', '2024-04-09 16:00:00'),
(2, 5, 'tourist', 'Violation of tour rules and regulations', '2024-04-12 17:00:00'),
(3, 10, 'tourist', 'Damage to tour property', '2024-03-22 18:00:00'),
(5, 7, 'guide', 'False information about tour itinerary', '2024-04-18 19:00:00');

-- Insert into offers
INSERT INTO offers (title, description, discount_percent, points_required, valid_till, created_on) VALUES
('Summer Special', 'Extra discount for summer tours', 15.00, 100, '2024-06-30', '2024-02-01 00:00:00'),
('Family Package', 'Special rates for family bookings', 20.00, 200, '2024-05-31', '2024-02-02 00:00:00'),
('Early Bird', 'Book 30 days in advance for discount', 10.00, 50, '2024-12-31', '2024-02-03 00:00:00'),
('Group Discount', 'Discount for groups of 5 or more', 25.00, 150, '2024-08-31', '2024-02-04 00:00:00'),
('Loyalty Reward', 'Exclusive offer for loyal customers', 30.00, 500, '2024-07-31', '2024-02-05 00:00:00'),
('Weekend Getaway', 'Special weekend tour rates', 12.00, 80, '2024-04-30', '2024-02-06 00:00:00'),
('Adventure Bundle', 'Discount on adventure tour packages', 18.00, 120, '2024-09-30', '2024-02-07 00:00:00'),
('First Time User', 'Welcome discount for new users', 25.00, 0, '2024-12-31', '2024-02-08 00:00:00'),
('Season Finale', 'End of season special offers', 35.00, 300, '2024-11-30', '2024-02-09 00:00:00'),
('Corporate Special', 'Special rates for corporate bookings', 40.00, 1000, '2024-10-31', '2024-02-10 00:00:00');

-- Insert into discounts
INSERT INTO discounts (discount_percent, tour_id, valid_till, created_on) VALUES
(10.00, 1, '2024-03-10', '2024-02-01 00:00:00'),
(15.00, 2, '2024-03-25', '2024-02-02 00:00:00'),
(20.00, 3, '2024-03-20', '2024-02-03 00:00:00'),
(12.00, 4, '2024-04-05', '2024-02-04 00:00:00'),
(8.00, 5, '2024-03-15', '2024-02-05 00:00:00'),
(25.00, 6, '2024-04-20', '2024-02-06 00:00:00'),
(18.00, 7, '2024-04-10', '2024-02-07 00:00:00'),
(22.00, 8, '2024-03-25', '2024-02-08 00:00:00'),
(30.00, 9, '2024-04-01', '2024-02-09 00:00:00'),
(5.00, 10, '2024-04-05', '2024-02-10 00:00:00');

-- Insert into payments
INSERT INTO payments (user_id, tour_id, method, requested_on, status) VALUES
(2, 1, 'credit_card', '2024-02-05 10:00:00', 'completed'),
(3, 1, 'bank_transfer', '2024-02-05 11:00:00', 'completed'),
(5, 1, 'mobile_banking', '2024-02-06 09:00:00', 'completed'),
(6, 2, 'credit_card', '2024-02-10 14:00:00', 'completed'),
(8, 2, 'bank_transfer', '2024-02-11 15:00:00', 'completed'),
(10, 3, 'mobile_banking', '2024-02-12 16:00:00', 'completed'),
(11, 3, 'credit_card', '2024-02-13 17:00:00', 'completed'),
(2, 4, 'bank_transfer', '2024-02-14 18:00:00', 'completed'),
(3, 5, 'mobile_banking', '2024-02-15 19:00:00', 'completed'),
(5, 6, 'credit_card', '2024-02-16 20:00:00', 'pending');

-- Insert into refunds
INSERT INTO refunds (user_id, tour_id, reason, approved_by, status) VALUES
(6, 7, 'Medical emergency', 1, 'approved'),
(8, 8, 'Change in work schedule', NULL, 'requested'),
(2, 7, 'Family emergency', 1, 'approved'),
(3, 8, 'Travel restrictions', NULL, 'requested'),
(5, 9, 'Duplicate booking', 1, 'approved'),
(10, 10, 'Weather concerns', NULL, 'requested'),
(11, 7, 'Personal reasons', 1, 'rejected'),
(2, 8, 'Found better offer', NULL, 'requested'),
(3, 9, 'Schedule conflict', 1, 'approved'),
(5, 10, 'Financial issues', NULL, 'requested');

-- Insert into guide_applications
INSERT INTO guide_applications (user_id, experience, bio, cv, status, applied_at) VALUES
(2, '5 years of adventure travel experience', 'Passionate about outdoor activities and local culture', 'cv_john_smith.pdf', 'rejected', '2024-01-15 09:00:00'),
(3, '3 years as travel blogger and tour organizer', 'Expert in cultural tours and photography', 'cv_sarah_johnson.pdf', 'pending', '2024-01-20 10:00:00'),
(5, '7 years mountain climbing experience', 'Certified mountaineer and first aid trained', 'cv_emma_wilson.pdf', 'approved', '2024-01-25 11:00:00'),
(6, '2 years local tour guiding', 'Knowledgeable about historical sites', 'cv_mike_chen.pdf', 'rejected', '2024-02-01 12:00:00'),
(8, '4 years as travel agency manager', 'Extensive knowledge of Bangladesh tourism', 'cv_lisa_kim.pdf', 'pending', '2024-02-05 13:00:00'),
(10, '6 years backpacking across Asia', 'Multilingual and experienced with international tourists', 'cv_tom_brown.pdf', 'approved', '2024-02-10 14:00:00'),
(11, '3 years as photography tour guide', 'Professional photographer and local expert', 'cv_sophia_lee.pdf', 'pending', '2024-02-15 15:00:00'),
(2, 'Updated experience with new certifications', 'Completed advanced guide training program', 'cv_john_smith_v2.pdf', 'pending', '2024-03-01 16:00:00'),
(3, 'Additional first aid and safety training', 'Enhanced skills for adventure tours', 'cv_sarah_johnson_v2.pdf', 'approved', '2024-03-05 17:00:00'),
(6, 'Completed guide certification course', 'Ready to provide professional tour services', 'cv_mike_chen_v2.pdf', 'pending', '2024-03-10 18:00:00');

-- Insert into guide_locations
INSERT INTO guide_locations (guide_id, latitude, longitude, updated_at) VALUES
(4, 23.810332, 90.412518, '2024-03-15 08:00:00'),
(7, 21.427200, 92.005800, '2024-04-02 09:00:00'),
(9, 24.891000, 91.869000, '2024-03-25 10:00:00'),
(12, 22.198000, 92.055000, '2024-04-10 11:00:00'),
(4, 23.810332, 90.412518, '2024-03-20 12:00:00'),
(7, 21.427200, 92.005800, '2024-04-03 13:00:00'),
(9, 24.891000, 91.869000, '2024-03-26 14:00:00'),
(12, 22.198000, 92.055000, '2024-04-11 15:00:00'),
(4, 23.810332, 90.412518, '2024-03-25 16:00:00'),
(7, 21.427200, 92.005800, '2024-04-04 17:00:00');

-- Insert into guide_reviews
INSERT INTO guide_reviews (guide_id, user_id, tour_id, rating, comment, created_at) VALUES
(4, 2, 1, 5, 'Excellent guide! Very knowledgeable about wildlife.', '2024-03-19 10:00:00'),
(4, 3, 1, 4, 'Good guide but could improve time management.', '2024-03-19 11:00:00'),
(7, 6, 2, 3, 'Average guiding skills, needs more enthusiasm.', '2024-04-04 12:00:00'),
(9, 10, 3, 5, 'Outstanding knowledge of tea garden history.', '2024-03-28 13:00:00'),
(12, 2, 4, 4, 'Safety conscious and experienced trek leader.', '2024-04-14 14:00:00'),
(4, 3, 5, 5, 'Made historical sites come alive with stories.', '2024-03-21 15:00:00'),
(7, 5, 6, 2, 'Poor communication and organization skills.', '2024-05-05 16:00:00'),
(9, 11, 3, 4, 'Friendly and accommodating guide.', '2024-03-29 17:00:00'),
(12, 5, 4, 5, 'Expert in mountain trails and safety procedures.', '2024-04-15 18:00:00'),
(4, 8, 5, 3, 'Knowledgeable but somewhat rushed the tour.', '2024-03-22 19:00:00');

-- Insert into calendar_events
INSERT INTO calendar_events (user_id, title, start_date, end_date, event_type) VALUES
(2, 'Sundarbans Adventure', '2024-03-15', '2024-03-18', 'tour'),
(3, 'Sundarbans Adventure', '2024-03-15', '2024-03-18', 'tour'),
(4, 'Sundarbans Tour - Guide', '2024-03-15', '2024-03-18', 'tour'),
(6, 'Cox''s Bazar Beach', '2024-04-01', '2024-04-03', 'tour'),
(7, 'Cox''s Bazar - Guide', '2024-04-01', '2024-04-03', 'tour'),
(10, 'Sylhet Tea Garden', '2024-03-25', '2024-03-27', 'tour'),
(9, 'Sylhet Tour - Guide', '2024-03-25', '2024-03-27', 'tour'),
(2, 'Bandarban Trek', '2024-04-10', '2024-04-13', 'tour'),
(4, 'Personal Vacation', '2024-05-01', '2024-05-07', 'busy'),
(7, 'Training Workshop', '2024-04-20', '2024-04-21', 'custom');

-- Insert into support_requests
INSERT INTO support_requests (tourist_id, tour_id, request_type, description, status, created_at) VALUES
(2, 1, 'Equipment Issue', 'Received wrong size kit', 'resolved', '2024-03-16 09:00:00'),
(3, 1, 'Food Allergy', 'Need special dietary arrangements', 'resolved', '2024-03-14 10:00:00'),
(6, 2, 'Accommodation', 'Room upgrade request', 'pending', '2024-03-30 11:00:00'),
(10, 3, 'Transport', 'Need pickup from different location', 'resolved', '2024-03-23 12:00:00'),
(2, 4, 'Medical', 'Require altitude sickness medication', 'pending', '2024-04-08 13:00:00'),
(5, 6, 'Payment', 'Payment method change request', 'resolved', '2024-04-25 14:00:00'),
(8, 2, 'Cancellation', 'Need to cancel due to emergency', 'pending', '2024-03-28 15:00:00'),
(11, 3, 'Special Assistance', 'Elderly parent needs assistance', 'resolved', '2024-03-24 16:00:00'),
(3, 5, 'Documentation', 'Lost tour confirmation', 'resolved', '2024-03-18 17:00:00'),
(6, 7, 'Refund', 'Refund status inquiry', 'pending', '2024-04-12 18:00:00');

-- Insert into tokens
INSERT INTO tokens (user_id, token_id, generated_time, expiry, is_used) VALUES
(2, 'token_abc123', '2024-03-15 08:30:00', '2024-03-15 18:30:00', true),
(3, 'token_def456', '2024-03-15 09:15:00', '2024-03-15 19:15:00', true),
(4, 'token_ghi789', '2024-03-15 07:45:00', '2024-03-15 17:45:00', false),
(5, 'token_jkl012', '2024-03-15 10:00:00', '2024-03-15 20:00:00', true),
(6, 'token_mno345', '2024-03-15 11:30:00', '2024-03-15 21:30:00', false),
(7, 'token_pqr678', '2024-03-15 08:20:00', '2024-03-15 18:20:00', true),
(8, 'token_stu901', '2024-03-15 12:00:00', '2024-03-15 22:00:00', true),
(9, 'token_vwx234', '2024-03-15 06:30:00', '2024-03-15 16:30:00', false),
(10, 'token_yz567', '2024-03-15 14:00:00', '2024-03-16 00:00:00', true),
(11, 'token_890abc', '2024-03-15 15:00:00', '2024-03-16 01:00:00', false);

-- Insert into req_money
INSERT INTO req_money (requester_id, receiver_id, amount, reason, status, created_at) VALUES
(2, 4, 500.00, 'Emergency expenses during tour', 'approved', '2024-03-16 10:00:00'),
(3, 7, 300.00, 'Lost wallet need immediate cash', 'pending', '2024-04-02 11:00:00'),
(5, 12, 800.00, 'Medical emergency treatment', 'approved', '2024-04-11 12:00:00'),
(6, 4, 200.00, 'Additional activity payment', 'rejected', '2024-04-03 13:00:00'),
(8, 9, 450.00, 'Souvenir shopping advance', 'pending', '2024-03-26 14:00:00'),
(10, 7, 600.00, 'Transportation change costs', 'approved', '2024-04-17 15:00:00'),
(11, 12, 350.00, 'Extra accommodation night', 'pending', '2024-04-08 16:00:00'),
(2, 9, 700.00, 'Equipment replacement', 'approved', '2024-04-12 17:00:00'),
(3, 4, 250.00, 'Food and miscellaneous', 'rejected', '2024-03-22 18:00:00'),
(5, 7, 400.00, 'Unexpected guide services', 'pending', '2024-04-18 19:00:00');

-- Insert into custom_packages
INSERT INTO custom_packages (user_id, package_name, description, status, created_at) VALUES
(2, 'Extended Sundarbans Tour', '5-day comprehensive wildlife tour', 'approved', '2024-02-20 09:00:00'),
(3, 'Luxury Beach Package', 'Private beach villa with personal guide', 'pending', '2024-02-25 10:00:00'),
(5, 'Extreme Mountain Challenge', 'Advanced level trekking expedition', 'approved', '2024-03-01 11:00:00'),
(6, 'Cultural Heritage Tour', 'Custom historical sites itinerary', 'rejected', '2024-03-05 12:00:00'),
(8, 'Family Adventure Package', 'Mixed activities for all ages', 'pending', '2024-03-10 13:00:00'),
(10, 'Photography Expedition', 'Professional photo tour with expert', 'approved', '2024-03-15 14:00:00'),
(11, 'Romantic Getaway', 'Private couple tour with luxury stays', 'pending', '2024-03-20 15:00:00'),
(2, 'Bird Watching Special', 'Expert guided bird watching tour', 'approved', '2024-03-25 16:00:00'),
(3, 'Corporate Retreat', 'Team building activities package', 'rejected', '2024-04-01 17:00:00'),
(5, 'Monsoon Adventure', 'Rainy season special tour package', 'pending', '2024-04-05 18:00:00');

-- Insert into tourist_emergency_contacts
INSERT INTO tourist_emergency_contacts (tourist_id, contact_name, relationship, phone) VALUES
(2, 'Jane Smith', 'Spouse', '+8801711111133'),
(2, 'Robert Johnson', 'Brother', '+8801711111134'),
(3, 'Michael Brown', 'Father', '+8801711111135'),
(5, 'David Wilson', 'Partner', '+8801711111136'),
(6, 'Sarah Davis', 'Sister', '+8801711111137'),
(8, 'Christopher Lee', 'Friend', '+8801711111138'),
(10, 'Amanda Taylor', 'Mother', '+8801711111139'),
(11, 'Daniel Martin', 'Husband', '+8801711111140'),
(3, 'Jennifer White', 'Sister', '+8801711111141'),
(5, 'Thomas Clark', 'Brother', '+8801711111142');

-- Insert into tour_attendance
INSERT INTO tour_attendance (tour_id, user_id, date, status, recorded_at) VALUES
(1, 2, '2024-03-15', 'present', '2024-03-15 08:00:00'),
(1, 3, '2024-03-15', 'present', '2024-03-15 08:00:00'),
(1, 5, '2024-03-15', 'present', '2024-03-15 08:00:00'),
(1, 2, '2024-03-16', 'present', '2024-03-16 07:45:00'),
(1, 3, '2024-03-16', 'absent', '2024-03-16 07:45:00'),
(1, 5, '2024-03-16', 'present', '2024-03-16 07:45:00'),
(2, 6, '2024-04-01', 'present', '2024-04-01 09:00:00'),
(2, 8, '2024-04-01', 'present', '2024-04-01 09:00:00'),
(3, 10, '2024-03-25', 'present', '2024-03-25 08:30:00'),
(3, 11, '2024-03-25', 'present', '2024-03-25 08:30:00');

-- Insert into transactions
INSERT INTO transactions (tour_id, added_by, received_by, amount, description, created_at) VALUES
(1, 1, 4, 12500.00, 'Sundarbans tour payment to guide', '2024-03-19 10:00:00'),
(2, 1, 7, 8500.00, 'Cox''s Bazar tour payment', '2024-04-04 11:00:00'),
(3, 1, 9, 7200.00, 'Sylhet tour guide payment', '2024-03-28 12:00:00'),
(4, 1, 12, 15000.00, 'Bandarban trek guide payment', '2024-04-14 13:00:00'),
(5, 1, 4, 2500.00, 'Dhaka historical tour payment', '2024-03-21 14:00:00'),
(6, 1, 7, 18000.00, 'Saint Martin island tour', '2024-05-05 15:00:00'),
(NULL, 1, 2, 500.00, 'Emergency fund disbursement', '2024-03-16 16:00:00'),
(NULL, 1, 5, 800.00, 'Medical expense reimbursement', '2024-04-11 17:00:00'),
(7, 1, 9, 9500.00, 'Rangamati lake tour advance', '2024-04-17 18:00:00'),
(8, 1, 12, 11000.00, 'Srimangal wildlife tour payment', '2024-03-31 19:00:00');