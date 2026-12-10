<?php
// Envoi du formulaire de demande d'audit MADADESK
// Hébergement : Hostinger (PHP). Les demandes arrivent sur contact@madadesk.agency.

$destinataire = 'contact@madadesk.agency';
$expediteur   = 'contact@madadesk.agency'; // doit être une adresse du domaine pour ne pas finir en spam

$langues = ['en' => 'anglais', 'es' => 'espagnol', 'it' => 'italien', 'ru' => 'russe'];
$lang    = $_POST['lang'] ?? '';
$lang    = isset($langues[$lang]) ? $lang : 'fr';
$en      = ($lang !== 'fr'); // toute version étrangère
$accueil = $en ? "/$lang/" : '/';
$merci   = $en ? "/$lang/thank-you.html" : '/merci.html';

if ($_SERVER['REQUEST_METHOD'] !== 'POST') {
    header('Location: /');
    exit;
}

// Honeypot : un robot remplit ce champ caché, un humain non
if (!empty($_POST['website'])) {
    header('Location: ' . $merci);
    exit;
}

function nettoyer($v) {
    $v = trim((string)$v);
    return str_replace(["\r", "\n", "%0a", "%0d"], ' ', $v);
}

$nom     = nettoyer($_POST['name'] ?? '');
$email   = filter_var(trim($_POST['email'] ?? ''), FILTER_VALIDATE_EMAIL);
$message = trim((string)($_POST['message'] ?? ''));

if ($nom === '' || !$email || $message === '' || mb_strlen($message) > 5000 || mb_strlen($nom) > 200) {
    header('Location: ' . $accueil . '?erreur=1#rdv');
    exit;
}

$sujet = '=?UTF-8?B?' . base64_encode(($en ? '[' . strtoupper($lang) . '] ' : '') . 'Demande d\'audit gratuit - ' . $nom) . '?=';

$corps  = "Nouvelle demande d'audit depuis madadesk.agency\n\n";
$corps .= "Langue du site : " . ($langues[$lang] ?? "français") . "\n";
$corps .= "Nom : $nom\n";
$corps .= "Email : $email\n\n";
$corps .= "Ce qui lui prend le plus de temps :\n$message\n\n";
$corps .= "---\nEnvoyé le " . date('d/m/Y à H:i') . "\n";

$entetes  = "From: MADADESK <$expediteur>\r\n";
$entetes .= "Reply-To: $email\r\n";
$entetes .= "MIME-Version: 1.0\r\n";
$entetes .= "Content-Type: text/plain; charset=UTF-8\r\n";
$entetes .= "Content-Transfer-Encoding: 8bit\r\n";

$ok = mail($destinataire, $sujet, $corps, $entetes, '-f' . $expediteur);

header('Location: ' . ($ok ? $merci : $accueil . '?erreur=2#rdv'));
exit;
