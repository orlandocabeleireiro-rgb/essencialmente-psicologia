<?php
/**
 * Plugin Name: EssencialMente SEO
 * Description: Títulos, descrições e partilha social (Open Graph) das páginas principais. Feito à medida; editar o mapa em em_seo_dados().
 */
if (!defined('ABSPATH')) exit;

function em_seo_dados() {
    if (!is_singular('page')) return null;
    $mapa = array(
        2615 => array(
            'Psicóloga Online em Portugal e no Brasil | EssencialMente',
            'Consultas de psicologia online com a Dra. Hérica Melo (OPP 029584 · CRP 21/00803): adolescentes, carreira, ansiedade e recomeços. Marque a sua consulta.',
        ),
        2629 => array(
            'Psicóloga Online para Adolescentes e Famílias | EssencialMente',
            'Acompanhamento psicológico online para adolescentes e orientação a pais, com 16 anos de experiência. Para famílias em Portugal, no Brasil ou longe de casa.',
        ),
        2630 => array(
            'Orientação Vocacional e de Carreira Online | EssencialMente',
            'Orientação vocacional e de carreira online: escolher um curso, mudar de área ou recomeçar a vida profissional, com o apoio de uma psicóloga.',
        ),
        2631 => array(
            'Mudanças e Recomeços: Psicologia Online | EssencialMente',
            'Apoio psicológico online em mudanças de país, luto, separações, maternidade e mudança de carreira. Para adultos e adolescentes, em Portugal e no Brasil.',
        ),
        2632 => array(
            'Ansiedade e Emoções: Terapia Online | EssencialMente',
            'Terapia cognitivo-comportamental online para ansiedade, autoestima, autocobrança e regulação emocional. Para adultos e adolescentes, em Portugal e no Brasil.',
        ),
        2716 => array(
            'Relacionamentos: Terapia Online e de Casal | EssencialMente',
            'Terapia online para relacionamentos: casal, família, amizades, limites e padrões que se repetem. Sessões individuais, de casal ou de orientação a pais.',
        ),
    );
    $id = get_queried_object_id();
    return isset($mapa[$id]) ? $mapa[$id] : null;
}

add_filter('pre_get_document_title', function ($titulo) {
    $d = em_seo_dados();
    return $d ? $d[0] : $titulo;
}, 99);

add_action('wp_head', function () {
    $d = em_seo_dados();
    if (!$d) return;
    $url  = get_permalink(get_queried_object_id());
    $foto = 'https://essencialmentepsi.com/wp-content/uploads/2026/12/herica-melo-psicologa-hd.jpg';
    echo '<meta name="description" content="' . esc_attr($d[1]) . '">' . "\n";
    echo '<meta property="og:locale" content="pt_PT">' . "\n";
    echo '<meta property="og:type" content="website">' . "\n";
    echo '<meta property="og:site_name" content="EssencialMente – Psicologia Online">' . "\n";
    echo '<meta property="og:title" content="' . esc_attr($d[0]) . '">' . "\n";
    echo '<meta property="og:description" content="' . esc_attr($d[1]) . '">' . "\n";
    echo '<meta property="og:url" content="' . esc_url($url) . '">' . "\n";
    echo '<meta property="og:image" content="' . esc_url($foto) . '">' . "\n";
    echo '<meta name="twitter:card" content="summary_large_image">' . "\n";
}, 1);
