<?php
// admin_config.php
// --- CHANGE THESE before using ---
define('ADMIN_USER', 'admin'); 
// Replace the hash below with password_hash('yourpassword', PASSWORD_BCRYPT)
define('ADMIN_PASS_HASH', '$2y$10$replace_this_with_your_hash_example');
// To generate a hash: you can run PHP locally: <?php echo password_hash('YourPasswordHere', PASSWORD_BCRYPT); ?>
// -------------------------------