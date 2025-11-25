<?php
include('config.php');
$users = $conn->query("SELECT * FROM users WHERE balance > 0");
while ($user = $users->fetch_assoc()) {
    $interest = round($user['balance'] * 0.01, 2);
    $uid = $user['id'];
    $conn->query("UPDATE users SET balance = balance + $interest WHERE id=$uid");
    $conn->query("INSERT INTO interest_history (user_id, interest_amount) VALUES ($uid, $interest)");
}
echo "Interest added.";
?>
